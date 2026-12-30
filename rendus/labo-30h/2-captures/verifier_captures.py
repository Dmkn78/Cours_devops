"""Contrôle structurel ; ne juge pas la pertinence visuelle d'un rectangle."""
import argparse, hashlib,json,struct
from PIL import Image
from pathlib import Path
import sys
def dimensions(p):
    with p.open('rb') as f: b=f.read(24)
    if len(b)!=24 or b[:8]!=b'\x89PNG\r\n\x1a\n' or b[12:16]!=b'IHDR': raise ValueError(f"{p.name}: pas PNG")
    try:
        with Image.open(p) as im:
            if im.format != "PNG":raise ValueError(f"{p.name}: format différent de PNG")
            im.verify()  # intégrité des blocs
        with Image.open(p) as im:
            im.load()  # décodage réel, y compris les données compressées
            return im.size
    except (OSError,ValueError,SyntaxError) as e:
        raise ValueError(f"{p.name}: PNG illisible ({type(e).__name__}: {e})") from e
def verifier(d):
    errs=[]
    try: doc=json.loads((d/'positions.json').read_text(encoding='utf-8'))
    except Exception as e:return [f"positions.json illisible : {e}"]
    for n in ('faits.md','pieges.md'):
        if not (d/n).is_file() or not (d/n).stat().st_size:errs.append(n+' absent/vide')
    cap=doc.get('captures',[])
    if not 5<=len(cap)<=9:errs.append(f"{len(cap)} captures au lieu de 5 à 9")
    seen=set(); named=set();size=(doc['image_size_px']['width'],doc['image_size_px']['height']);control=0
    prev=None
    for c in cap:
        p=d/c['capture'];named.add(c['capture'])
        if not p.is_file():errs.append(f"{p.name} absent");continue
        try:
            if dimensions(p)!=size:errs.append(p.name+' dimensions incohérentes')
        except ValueError as e:errs.append(str(e));continue
        sha=hashlib.sha256(p.read_bytes()).hexdigest()
        if sha in seen:errs.append(p.name+' capture en double')
        seen.add(sha)
        if not c.get('elements'):errs.append(p.name+' aucun élément')
        for e in c.get('elements',[]):
            x,y,w,h=[e[k] for k in ('x','y','width','height')]
            if min(x,y)<0 or min(w,h)<1 or x+w>size[0] or y+h>size[1]:errs.append(p.name+' rectangle hors image : '+e['element'])
            if not e.get('text') or e.get('capture')!=c['capture']:errs.append(p.name+' texte/nom manquant')
        if prev and prev['url']==c['url'] and 'y' in c['viewport'] and 'y' in prev['viewport']:
            if c.get('scroll_delta_px')!=c['viewport']['y']-prev['viewport']['y']:errs.append(p.name+' défilement incohérent')
        prev=c
        cp=d/'controle'/(p.stem+'-controle.png')
        if cp.exists():
            try:
                if dimensions(cp)!=size:errs.append(cp.name+' dimensions incohérentes')
                else:control+=len(c.get('elements',[]))
            except ValueError as e:errs.append(str(e))
    if named!={x.relative_to(d).as_posix() for x in (d/'captures').glob('*.png')}:errs.append('capturés et indexés différents')
    if control<3:errs.append('Moins de trois rectangles en contrôle')
    return errs
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument('dossier',type=Path);a=p.parse_args()
    e=verifier(a.dossier);print('\n'.join(e) if e else 'OK : 5–9 PNG décodés, dimensions, rectangles, défilements et pièces attendues.');sys.exit(bool(e))
