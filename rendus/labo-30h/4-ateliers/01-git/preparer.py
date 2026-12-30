"""Crée un dépôt Git local fictif dans un dossier NOUVEAU uniquement."""
import argparse,subprocess
from pathlib import Path
p=argparse.ArgumentParser()
p.add_argument('destination',type=Path)
a=p.parse_args()
root=a.destination
root.mkdir(parents=False,exist_ok=False)
def git(*args):
    return subprocess.run(['git','-C',str(root),*args],check=True,capture_output=True,text=True).stdout
git('init','-b','main')
git('config','user.name','Atelier fictif')
git('config','user.email','atelier@example.invalid')
git('config','commit.gpgsign','false')
f=root/'prix.py'
f.write_text('TAUX = 0.02\nNOMINAL = 1000\nprint(NOMINAL / (1 + TAUX))\n')
git('add','prix.py');git('commit','-m','Initial : calcul de valeur actuelle')
git('switch','-c','risque')
f.write_text('TAUX = 0.03\nNOMINAL = 1000\nprint(NOMINAL / (1 + TAUX))\n')
git('add','prix.py');git('commit','-m','Risque : taux de scénario 3 %')
git('switch','main')
f.write_text('TAUX = 0.025\nNOMINAL = 1000\nprint(NOMINAL / (1 + TAUX))\n')
git('add','prix.py');git('commit','-m','Marché fictif : taux retenu 2,5 %')
print('Dépôt local prêt. Aucun distant configuré.')
