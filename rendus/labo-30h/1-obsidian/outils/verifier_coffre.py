"""Contrôle structurel des fichiers ; ne remplace pas Obsidian. Requiert PyYAML."""
import argparse
from collections import Counter
import json
from pathlib import Path
import re
import sys
import unicodedata
import yaml

LIEN = re.compile(r"\[\[([^\[\]]+)\]\]")
ENTETE = re.compile(r"\A---\s*\n(.*?)\n---\s*\n", re.S)
TITRE = re.compile(r"^#{1,6}\s+(.+?)\s*$", re.M)
TYPES = {".md", ".canvas", ".base"}

def cle(s):
    return unicodedata.normalize("NFC",s).casefold()

def contenu(path):
    t = path.read_text(encoding="utf-8")
    match = ENTETE.match(t)
    return (yaml.safe_load(match.group(1)), t[match.end():]) if match else ({},t)

def verifier(root):
    root = root.resolve()
    if not root.is_dir():
        return ["Coffre absent : " + root.name]
    files = sorted(p for p in root.rglob("*") if p.is_file() and p.suffix in TYPES)
    md = [p for p in files if p.suffix == ".md"]
    errors, incoming, data = [], Counter(), {}
    names, paths = {}, {}
    for p in files:
        name = cle(p.stem)
        names.setdefault(name,[]).append(p)
        paths[cle(p.relative_to(root).as_posix())]=p
        if "#" in p.stem or "|" in p.stem:
            errors.append(f"{p.relative_to(root)} : nom ambigu pour un wikilink (# ou |)")
    for name, group in names.items():
        if len(group)>1:
            errors.append("Nom doublon : "+", ".join(str(x.relative_to(root)) for x in group))
    for p in md:
        try:
            prop, body = contenu(p)
            if not isinstance(prop,dict):
                raise ValueError("frontmatter non objet")
        except Exception as e:
            errors.append(f"{p.relative_to(root)} : YAML de propriétés illisible ({type(e).__name__})")
            continue
        data[p]=(prop,body)
        if p.name != "Accueil.md":
            for key in ("type","source","verifie_le","statut"):
                if not prop.get(key):
                    errors.append(f"{p.relative_to(root)} : propriété {key} manquante")
            if prop.get("source") and not str(prop["source"]).startswith(("https://","observation locale")):
                errors.append(f"{p.relative_to(root)} : source non identifiée")
        if prop.get("type") == "notion":
            for key in ("domaine","niveau"):
                if not prop.get(key):
                    errors.append(f"{p.relative_to(root)} : propriété {key} manquante")
            if len(body.split())>150:
                errors.append(f"{p.relative_to(root)} : notion >150 mots")
            if len(set(LIEN.findall(body)))<2:
                errors.append(f"{p.relative_to(root)} : moins de 2 liens")
    def resolve(target, origin):
        text = target.split("|",1)[0].strip()
        name, sep, heading = text.partition("#")
        if not name:
            dest = origin
        elif "/" in name:
            # chemins relatifs au coffre ; les liens courts sont uniques.
            dest=paths.get(cle(name)) or paths.get(cle(name+".md"))
        else:
            name=Path(name).stem if Path(name).suffix in TYPES else name
            group=names.get(cle(name),[])
            dest=group[0] if len(group)==1 else None
        if dest is None:
            errors.append(f"{origin.relative_to(root)} : lien cassé ou ambigu [[{target}]]")
        elif sep and heading and dest.suffix==".md":
            body = data.get(dest,({},""))[1]
            if heading.startswith("^"):
                if not re.search(r"\^"+re.escape(heading[1:])+r"(?:\s|$)",body):
                    errors.append(f"{origin.relative_to(root)} : bloc absent [[{target}]]")
            elif cle(heading.strip()) not in {cle(h.strip()) for h in TITRE.findall(body)}:
                errors.append(f"{origin.relative_to(root)} : titre absent [[{target}]]")
        if dest is not None and dest != origin:
            incoming[dest]+=1
    for p,(_,text) in data.items():
        for link in LIEN.findall(text):
            resolve(link,p)
    for p in files:
        if p.suffix==".canvas":
            try:
                doc=json.loads(p.read_text(encoding="utf-8"))
                assert isinstance(doc,dict)
                nodes=doc.get("nodes",[]); edges=doc.get("edges",[])
                assert isinstance(nodes,list) and isinstance(edges,list)
                ids=set()
                for n in nodes:
                    assert isinstance(n["id"],str) and n["id"] and n["id"] not in ids
                    ids.add(n["id"])
                    assert n["type"] in ("text","group","link","file")
                    assert all(type(n[k]) is int for k in ("x","y","width","height"))
                    assert n["width"]>0 and n["height"]>0
                    if n["type"]=="file":
                        assert isinstance(n.get("file"),str) and n["file"]
                        assert (root/n["file"]).resolve().is_relative_to(root)
                        assert (root/n["file"]).is_file(), "fichier Canvas absent"
                        pp=(root/n["file"]).resolve()
                        if pp in files: incoming[pp]+=1
                    elif n["type"]=="text":assert isinstance(n.get("text"),str)
                    elif n["type"]=="link":assert isinstance(n.get("url"),str)
                edge_ids=set()
                for e in edges:
                    assert isinstance(e["id"],str) and e["id"] not in edge_ids and e["id"]
                    edge_ids.add(e["id"])
                    assert e["fromNode"] in ids and e["toNode"] in ids
                    for k in ("fromSide","toSide"):
                        if k in e:assert e[k] in ("top","right","bottom","left")
                    for k in ("fromEnd","toEnd"):
                        if k in e:assert e[k] in ("none","arrow")
            except Exception as e:
                errors.append(f"{p.relative_to(root)} : Canvas invalide ({type(e).__name__}: {e})")
        elif p.suffix==".base":
            try:
                doc=yaml.safe_load(p.read_text(encoding="utf-8"))
                assert isinstance(doc,dict) and isinstance(doc.get("views"),list) and doc["views"]
                assert all(isinstance(v,dict) and isinstance(v.get("type"),str) and isinstance(v.get("name"),str) for v in doc["views"])
            except Exception as e:
                errors.append(f"{p.relative_to(root)} : Base YAML illisible ou vues manquantes ({type(e).__name__})")
    for p in md:
        if not incoming[p]:
            errors.append(f"{p.relative_to(root)} : aucun lien entrant")
    if not md:
        errors.append("Aucune note Markdown")
    return errors

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("coffre",nargs="?",type=Path,default=Path(__file__).resolve().parents[1]/"coffre")
    args=parser.parse_args()
    errors=verifier(args.coffre)
    if errors:
        print("\n".join(errors)); print(f"ÉCHEC : {len(errors)} erreur(s)"); return 1
    print("OK : liens, propriétés, sources, longueur, Canvas et Bases (structure seulement).")
    return 0
if __name__=="__main__":
    sys.exit(main())
