"""Contrôle du scoreur; échantillons construits, pas un run de LLM."""
import json,math,subprocess,sys,tempfile
from pathlib import Path
d=Path(__file__).resolve().parent
def run(a,b=None,expected=0):
    args=[sys.executable,str(d/'scorer30.py'),str(d/'CAS-30.json'),str(a)]
    if b:args.append(str(b))
    p=subprocess.run(args+['--json'],capture_output=True,text=True,timeout=10)
    assert p.returncode==expected,(p.returncode,p.stdout,p.stderr)
    return json.loads(p.stdout) if expected!=4 else p.stdout
try:
    A=d/'FIXTURE-30-A.json';B=d/'FIXTURE-30-B.json'
    r=run(A)
    assert r['A']['moyenne_sur_10']==10 and r['A']['ecart_type_echantillon']==0
    r=run(A,A)
    assert r['comparaison']['contient_zero'] and r['comparaison']['ic95_t_apparie']==[0,0]
    assert set(r['comparaison']['difference_cas_par_cas'].values())=={0}
    print('Identique A/A : IC [0,0], contient zéro ; rc=0')
    r=run(A,B,2)
    raw=json.loads(B.read_text());tot=[sum(n['note'] for n in x['notes']) for x in raw['cas']]
    mu=sum(tot)/30;sd=math.sqrt(sum((x-mu)**2 for x in tot)/29)
    assert math.isclose(r['B']['moyenne_sur_10'],mu,abs_tol=1e-12)
    assert math.isclose(r['B']['ecart_type_echantillon'],sd,abs_tol=1e-12)
    c=r['comparaison']
    assert math.isclose(c['difference_moyenne'],10-mu,abs_tol=1e-12)
    assert math.isclose(c['ecart_type_differences'],sd,abs_tol=1e-12)
    marge=2.045229642132703*sd/math.sqrt(30)
    assert all(math.isclose(x,y,abs_tol=1e-12) for x,y in zip(c['ic95_t_apparie'],[10-mu-marge,10-mu+marge]))
    assert len(c['difference_cas_par_cas'])==30 and r['B']['echecs_critiques']
    print('A/B : statistiques recalculées, 30 différences, échecs critiques signalés rc=2')
    with tempfile.TemporaryDirectory() as t:
        bad=Path(t)/'faux.json'
        x=json.loads(A.read_text());x['cas'][0]['notes'][0]['note']=3;bad.write_text(json.dumps(x))
        assert 'note 0,1,2' in run(bad,expected=4)
        x=json.loads(A.read_text());x['cas'].pop();bad.write_text(json.dumps(x))
        assert 'cas manquants' in run(bad,expected=4)
        print('Notes hors échelle et cas absent : refusés rc=4')
    print('OK : banc 30, moyenne, écart-type, intervalle et contrôles négatifs ; fixtures uniquement')
except AssertionError as e:
    print('ÉCHEC :',e);sys.exit(1)
