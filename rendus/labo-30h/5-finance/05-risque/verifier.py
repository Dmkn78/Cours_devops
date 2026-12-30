import argparse,csv,math,sys
from pathlib import Path
from PIL import Image
from generer import lignes
p=argparse.ArgumentParser();p.add_argument('dossier',nargs='?',type=Path,default=Path(__file__).parent);a=p.parse_args()
try:
    expected=lignes()
    with (a.dossier/'chocs.csv').open() as f:
        rows=list(csv.reader(f))
    assert rows[0]==['choc_S','variation_exacte','delta','delta_gamma','erreur_delta','erreur_delta_gamma'],'en-tête incorrect'
    assert len(rows)==42,'41 chocs entiers de -20 à +20 requis'
    for got,exp in zip(rows[1:],expected):
        assert len(got)==6
        for g,e in zip(got,exp):assert math.isclose(float(g),e,rel_tol=0,abs_tol=1e-8),f'choc {exp[0]} valeur incohérente : {g} au lieu de {e}'
    assert expected[20]==(0,0.,0.,0.,0.,0.),'variation non nulle à choc nul'
    assert max(abs(x[5]) for x in expected)<max(abs(x[4]) for x in expected),'gamma ne réduit pas erreur maximale dans ce scénario'
    with Image.open(a.dossier/'chocs.png') as im:im.load();assert im.width>=1000 and im.height>=800,'graphique trop petit'
    print('OK : 41 lignes recalculées, choc nul, erreur max et PNG décodé')
except (AssertionError,OSError,ValueError) as e:
    print('ÉCHEC :',e);sys.exit(1)
