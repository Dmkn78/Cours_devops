import importlib.util,sys,math
from pathlib import Path
f=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('solution.py')
s=importlib.util.spec_from_file_location('swaps_test',f);m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
try:
    rates=[.02,.025,.028,.03];D=m.bootstrap(rates)
    refs=[.980392,.951698,.920138,.887799]
    assert len(D)==4
    for i,(d,e,r) in enumerate(zip(D,refs,rates),1):
        assert round(d,6)==e,f'D({i}) attendu {e:.6f}, obtenu {d:.9f}'
        # Replicage indépendant de la somme des jambes par cashflows.
        pv=1-D[i-1]-sum(r*x for x in D[:i])
        assert abs(pv)<1e-12,f'swap {i} non par : {pv}'
        assert abs(m.swap_pv(D,i,r,1000000))<1e-6,'PV nominal 1M non nulle'
    other=[.01,.035,.02]
    E=m.bootstrap(other)
    for i,r in enumerate(other,1):
        assert abs(1-E[i-1]-r*sum(E[:i]))<1e-12,'autre courbe ne repricent pas'
    for rates in ([],[-1], [float('nan')], [.02,10]):
        try:m.bootstrap(rates)
        except ValueError:pass
        else:raise AssertionError(f'courbe invalide acceptée : {rates}')
    print('OK : 4 facteurs à 6 décimales, 4 swaps PV nulle, autre courbe et refus')
except AssertionError as e:
    print('ÉCHEC :',e);sys.exit(1)
