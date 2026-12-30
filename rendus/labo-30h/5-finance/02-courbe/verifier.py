import argparse, importlib.util
from math import exp,isclose,log,sqrt
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('fichier',type=Path);a=p.parse_args()
def proche(a,b):
    assert isclose(a,b,abs_tol=1e-10,rel_tol=0),f'attendu {b}, obtenu {a}'
try:
    spec=importlib.util.spec_from_file_location('candidate',a.fichier)
    mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
    q=[(1,0,98),(2,5,99.4),(3,4,96.96)]
    D=mod.bootstrap(q)
    for t,d in [(0,1),(1,.98),(2,.90),(3,.86)]:proche(D[t],d)
    for t,c,P in q:
        flux=[(i,c) for i in range(1,t)]+[(t,100+c)]
        proche(mod.prix(flux,D),P)
    proche(mod.facteur(1.5,D),sqrt(.98*.90))
    proche(mod.taux_zero(2,D),-log(.90)/2)
    # Prouver réponse non codée en dur avec un autre jeu fictif (inclut taux négatif).
    autre=[(1,0,101),(2,2,102.49)]
    E=mod.bootstrap(autre)
    proche(E[1],1.01);proche(E[2],(102.49-2.02)/102)
    proche(mod.prix([(1,2),(2,102)],E),102.49)
    proche(mod.prix(iter([(1,2),(2,102)]),E),102.49)
    for quotes in ([(2,5,99)],[(1,0,98),(2,5,1)],[(1,-5,98)],[]):
        try:mod.bootstrap(quotes)
        except ValueError:pass
        else:raise AssertionError(f'courbe invalide acceptée : {quotes}')
    for t in (-1,4):
        try:mod.facteur(t,D)
        except ValueError:pass
        else:raise AssertionError('extrapolation acceptée')
    # Contre-exemple d'identifiabilité : les deux courbes repricent le zéro-coupon,
    # mais pas l'obligation avec un flux supplémentaire à t=1.
    A={0:1,1:.98,2:.90}; B={0:1,1:.94,2:.90}
    proche(mod.prix([(2,100)],A),90);proche(mod.prix([(2,100)],B),90)
    proche(mod.prix([(1,5),(2,105)],A),99.4);proche(mod.prix([(1,5),(2,105)],B),99.2)
    print('OK : 3 repricings, autre courbe, interpolation, taux, 6 refus et contre-exemple')
except Exception as e:
    print('ÉCHEC :',type(e).__name__,e)
    raise SystemExit(1)
