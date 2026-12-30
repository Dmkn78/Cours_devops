"""Générer un coffre cyclique exclusivement dans un dossier vide."""
import argparse
from pathlib import Path
def fabriquer(path,n):
    if n<3:raise ValueError("au moins trois notes")
    path.mkdir(parents=True,exist_ok=True)
    if any(path.iterdir()):raise ValueError("dossier non vide")
    for i in range(n):
        p=path/f"Note-{i:05}.md"
        p.write_text(f"---\ntype: notion\ndomaine: git\nniveau: 1\nsource: https://git-scm.com/docs\nverifie_le: 2026-12-30\nstatut: a_apprendre\n---\n# Note {i}\nExemple artificiel. [[Note-{(i+1)%n:05}]] [[Note-{(i+2)%n:05}]]\n",encoding="utf-8")
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("dossier",type=Path);p.add_argument("n",type=int)
    a=p.parse_args();fabriquer(a.dossier,a.n)
