"""Contrôle du contrat pédagogique, complémentaire au contrôle des liens."""
import argparse, sys, json
from pathlib import Path
from collections import Counter
import yaml
def verifier(root):
    counts=Counter()
    for f in (root/"notions").glob("*.md"):
        props=yaml.safe_load(f.read_text(encoding="utf-8").split("---",2)[1])
        counts[props["domaine"]]+=1
    errors=[]
    attendu={"git":10,"docker":8,"tests":8,"kubernetes":7,"python":7}
    if counts!=attendu:errors.append(f"Notions : {dict(counts)} ; attendu {attendu}")
    questions=list((root/"questions").glob("*.md"))
    if len(questions)<60:errors.append(f"Questions : {len(questions)} < 60")
    for f in questions:
        if "> [!question]-" not in f.read_text(encoding="utf-8"):errors.append(f"Réponse non repliée : {f.name}")
    erreurs=list((root/"erreurs").glob("*.md"))
    if len(erreurs)<15:errors.append(f"Erreurs : {len(erreurs)} < 15")
    n=len(json.loads((root/"cartes/du-code-au-serveur.canvas").read_text())["nodes"])
    if not 12<=n<=18:errors.append(f"Canvas : {n} blocs")
    nb=len(list((root/"tableaux").glob("*.base")))
    if nb!=3:errors.append(f"Bases : {nb} au lieu de 3")
    return errors,f"{sum(counts.values())} notions, {len(questions)} questions, {len(erreurs)} erreurs, {n} blocs, {nb} bases"
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("coffre",nargs="?",type=Path,default=Path(__file__).resolve().parents[1]/"coffre")
    a=p.parse_args(); e,s=verifier(a.coffre)
    print("\n".join(e) if e else "OK : "+s);sys.exit(bool(e))
