"""Valide l'objectif, pas seulement la présence du fichier."""
import argparse, ast, subprocess, sys
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('dossier',type=Path);a=p.parse_args()
def git(*args):
    return subprocess.run(['git','-C',str(a.dossier),*args],check=True,capture_output=True,text=True).stdout.rstrip()
try:
    assert git('branch','--show-current')=='main','revenir sur main du dépôt fictif'
    assert not git('status','--porcelain'),'dépôt sale ou conflit non résolu'
    parents=git('rev-list','--parents','-n','1','HEAD').split()
    assert len(parents)==3,'HEAD doit avoir deux parents'
    assert parents[2]==git('rev-parse','risque'),'le deuxième parent doit être la branche risque'
    assert git('merge-base','--is-ancestor','risque','HEAD')=='','branche risque non intégrée'
    code=ast.parse((a.dossier/'prix.py').read_text())
    lines={n.targets[0].id:ast.literal_eval(n.value) for n in code.body if isinstance(n,ast.Assign) and len(n.targets)==1 and isinstance(n.targets[0],ast.Name)}
    assert lines.get('TAUX')==0.03 and lines.get('NOMINAL')==1000,'scénario demandé : 3 %, nominal 1000'
    expected=ast.parse('TAUX = 0.03\nNOMINAL = 1000\nprint(NOMINAL / (1 + TAUX))\n')
    assert ast.dump(code)==ast.dump(expected),'formule ou contenu inattendu'
    print('OK : fusion terminée, deux parents, taux de scénario 3 %, dépôt propre')
except (AssertionError,OSError,ValueError,SyntaxError,subprocess.CalledProcessError) as e:
    print('ÉCHEC :',e)
    sys.exit(1)
