"""Tests avec valeur repère, quadrature indépendante et invariants."""
import argparse, importlib.util
from math import erfc, exp, isclose, pi, sqrt
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('fichier',type=Path);a=p.parse_args()
def proche(a,b,abs_tol=1e-8):
    assert isclose(a,b,rel_tol=0,abs_tol=abs_tol), f"attendu {b}, obtenu {a}"

def integrale(S,K,T,r,sigma,kind):
    # Espérance de payoff sous la loi N(0,1), Simpson sur [-10,10].
    # Référence distincte de la formule fermée; erreur de troncature négligeable ici.
    n=20000; h=20/n
    total=0.
    for i in range(n+1):
        z=-10+i*h
        ST=S*exp((r-sigma*sigma/2)*T+sigma*sqrt(T)*z)
        payoff=max((ST-K) if kind=='call' else (K-ST),0)
        poids=1 if i in (0,n) else (4 if i%2 else 2)
        total+=poids*payoff*exp(-z*z/2)/sqrt(2*pi)
    return exp(-r*T)*h*total/3

try:
    spec=importlib.util.spec_from_file_location('candidate',a.fichier)
    mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
    c,put=mod.prix(100,100,1,.05,.2)
    proche(c,10.450583572185565);proche(put,5.573526022256971)
    for S,K,T,r,s in [(100,110,.75,.03,.35),(80,70,2,-.01,.22),(125,100,.5,0,.4)]:
        c,put=mod.prix(S,K,T,r,s)
        proche(c,integrale(S,K,T,r,s,'call'),2e-5)
        proche(put,integrale(S,K,T,r,s,'put'),2e-5)
        proche(c-put,S-K*exp(-r*T))
        assert max(S-K*exp(-r*T),0)-1e-8<=c<=S+1e-8
        assert max(K*exp(-r*T)-S,0)-1e-8<=put<=K*exp(-r*T)+1e-8
    assert mod.prix(105,100,0,.05,.2)==(5,0)
    c,p=mod.prix(100,100,1,.05,0)
    proche(c,100-100*exp(-.05));proche(p,0)
    assert mod.prix(100,100,1,.05,.3)[0]>mod.prix(100,100,1,.05,.2)[0]
    for args in [(0,100,1,.05,.2),(100,-1,1,.05,.2),(100,100,-1,.05,.2),(100,100,1,.05,-.2),(100,100,1,float('nan'),.2)]:
        try:mod.prix(*args)
        except ValueError:pass
        else:raise AssertionError(f'paramètre invalide accepté : {args}')
    print('OK : repère, 3 quadratures call/put, parité, bornes, limites, volatilité et 5 refus')
except Exception as e:
    print('ÉCHEC :',type(e).__name__,e)
    raise SystemExit(1)
