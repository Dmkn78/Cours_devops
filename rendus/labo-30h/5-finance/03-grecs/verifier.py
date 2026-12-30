import importlib.util,sys
from math import isclose
from pathlib import Path
f=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('solution.py')
s=importlib.util.spec_from_file_location('grecs_test',f);m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
try:
    args=(100,100,1,.05,.2)
    refs=(.636831,.018762,37.524035)
    for nom,x,y,z in zip(('delta','gamma','vega'),m.grecs(*args),m.differences(*args),refs):
        assert round(x,6)==z,f'{nom}: attendu {z:.6f}, obtenu {x:.9f}'
        assert isclose(x,y,abs_tol=2e-6,rel_tol=0),f'{nom}: analytique {x}, bump {y}'
    for a in ((90,100,.5,.02,.3),(130,100,2,-.01,.25)):
        for x,y in zip(m.grecs(*a),m.differences(*a)):
            assert isclose(x,y,abs_tol=2e-6,rel_tol=0),f'autre scénario {a}: {x} != {y}'
    print('OK : trois valeurs à 6 décimales et différences finies sur trois scénarios')
except AssertionError as e:
    print('ÉCHEC :',e);sys.exit(1)
