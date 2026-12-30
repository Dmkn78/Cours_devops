"""Petits ateliers Python/SQLite : entrées synthétiques, aucune dépendance externe."""
from pathlib import Path
import json,subprocess,sys,sqlite3,tempfile,csv
def put(root,name,s):(root/name).write_text(s,encoding='utf-8')
def call(root,name,*args):
    p=subprocess.run([sys.executable,str(root/name),*map(str,args)],cwd=root,capture_output=True,text=True,timeout=20)
    if p.returncode:raise AssertionError(p.stderr.strip().splitlines()[-1] if p.stderr.strip() else f'rc={p.returncode}')
    return p.stdout.strip()
def run_function(root,module,fn,data):
    # Nouveau processus pour éviter le cache d'import et isoler les tests des modifications.
    code=f'import json, {module} as m; print(json.dumps(m.{fn}(*json.loads(__import__("sys").argv[1]))))'
    p=subprocess.run([sys.executable,'-c',code,json.dumps(data)],cwd=root,capture_output=True,text=True,timeout=20)
    if p.returncode:raise AssertionError(p.stderr.strip().splitlines()[-1] if p.stderr.strip() else f'rc={p.returncode}')
    try:return json.loads(p.stdout)
    except ValueError:raise AssertionError('sortie JSON attendue')
def check(actual,expected,label):
    assert actual==expected,f'{label}: attendu {expected!r}, obtenu {actual!r}'

START6="""def produit(q,p): return q*p
def devise(t): return t['devise']
def prix(s): return int(s)
def rendement(a,b): return b/a-1
def dernier(x): return x[-1]
"""
SOLUTION6="""def produit(q,p): return int(q)*float(p)
def devise(t): return t.get('devise','INCONNUE')
def prix(s): return float(s)
def rendement(a,b): return None if a==0 else b/a-1
def dernier(x): return x[-1] if x else None
"""
def prep_6(r):put(r,'travail.py',START6)
def solve_6(r):put(r,'travail.py',SOLUTION6)
def wrong_6(r):
    # Le programme ne plante plus, mais transformer les valeurs manquantes en zéro/EUR est faux.
    put(r,'travail.py',SOLUTION6.replace("t.get('devise','INCONNUE')","t.get('devise','EUR')").replace('None if a==0','0 if a==0').replace('x[-1] if x else None','x[-1] if x else 0'))
def verify_6(r):
    tests=[('produit',['2','98.50'],197.0),('devise',[{}],'INCONNUE'),('prix',['98.50'],98.5),('rendement',[0,10],None),('dernier',[[]],None),('produit',[3,10],30),('devise',[{'devise':'USD'}],'USD'),('prix',['7'],7.0),('rendement',[100,125],.25),('dernier',[[2,3]],3)]
    errors=[]
    for fn,args,e in tests:
        try:check(run_function(r,'travail',fn,args),e,fn)
        except AssertionError as ex:errors.append(f'{fn}: {ex}')
    assert not errors,' ; '.join(errors)

INSTRUMENT="""from dataclasses import dataclass
@dataclass
class Position:
    devise: str
    quantite: int
    prix_centimes: int
    def valeur(self):
        return QUANTITY * self.prix_centimes
"""
PRICING="""def exposition(positions):
    resultat={}
    for p in positions:
        resultat[p.devise]=resultat.get(p.devise,0)+p.valeur()
    return resultat
"""
TEST7="""import unittest
from instrument import Position
from pricing import exposition
class Contrat(unittest.TestCase):
    def test_long(self):
        self.assertEqual(Position('EUR',2,9800).valeur(),19600)
    def test_court(self):
        self.assertEqual(Position('USD',-1,10000).valeur(),-10000)
    def test_exposition(self):
        self.assertEqual(exposition([Position('EUR',2,50),Position('EUR',-1,20),Position('USD',1,70)]),{'EUR':80,'USD':70})
    def test_vide(self):
        self.assertEqual(exposition([]),{})
if __name__=='__main__':unittest.main()
"""
def prep_7(r):
    put(r,'instrument.py',INSTRUMENT.replace('QUANTITY','abs(self.quantite)'))
    put(r,'pricing.py',PRICING);put(r,'test_pricing.py',TEST7)
def solve_7(r):put(r,'instrument.py',INSTRUMENT.replace('QUANTITY','self.quantite'))
def wrong_7(r):
    solve_7(r);put(r,'pricing.py',PRICING.replace("resultat.get(p.devise,0)+p.valeur()","p.valeur()"))
def verify_7(r):
    p=subprocess.run([sys.executable,'-m','unittest','-v','test_pricing.py'],cwd=r,capture_output=True,text=True,timeout=20)
    assert p.returncode==0,'tests trois fichiers : '+next((x for x in p.stderr.splitlines() if 'AssertionError' in x),p.stderr.strip())
    # Référence externe indépendante du fichier de tests modifiable.
    p=subprocess.run([sys.executable,'-c',"from instrument import Position; from pricing import exposition; import json; print(json.dumps(exposition([Position('JPY',3,10),Position('JPY',-5,10),Position('EUR',1,100)])))"],cwd=r,capture_output=True,text=True,timeout=20)
    assert p.returncode==0,'test externe échoué'
    check(json.loads(p.stdout),{'JPY':-20,'EUR':100},'exposition externe')

START8="""def pnl(values):
    total=0
    for i in range(len(values)-1):
        total += values[i]
    return total

if __name__=='__main__':
    print(pnl([4,-2,7]))
"""
def prep_8(r):put(r,'travail.py',START8)
def solve_8(r):
    p=subprocess.run([sys.executable,'-m','pdb','-c','break 4','-c','continue','-c','p i','-c','p values','-c','p len(values)','-c','continue','-c','p i','-c','continue','-c','quit','travail.py'],cwd=r,capture_output=True,text=True,timeout=20)
    observed=[l.strip() for l in p.stdout.splitlines() if l.strip() in ('0','1','2','3','[4, -2, 7]')]
    assert p.returncode==0 and observed==['0','[4, -2, 7]','3','1','2'],'trace PDB attendue non observée'
    print('PDB : i puis values puis len, prochain i, puis sortie du programme :')
    for l in observed:print(l)
    print('i=0 puis 1 seulement ; sortie 2 au lieu de 9.')
    put(r,'travail.py',START8.replace('range(len(values)-1)','range(len(values))'))
def wrong_8(r):put(r,'travail.py',START8.replace('range(len(values)-1)','range(1,len(values))'))
def verify_8(r):
    for x,e in (([4,-2,7],9),([5],5),([],0),([-7,2],-5)):
        check(run_function(r,'travail','pnl',[x]),e,f'PNL {x}')

CSV9="""id,instrument,quantite,prix
T1,A,2,98.50
T2,B,,100.00
T1,A,2,98.50
T3,A,-1,96.00
T4,C,3,
T5,D,1,7.00
"""
START9="""import csv
def nettoyer(chemin):
    with open(chemin,newline='') as f:
        return list(csv.DictReader(f)), []
"""
SOLUTION9="""import csv
from decimal import Decimal, InvalidOperation
def nettoyer(chemin):
    valides=[]; rejetes=[]; seen={}
    with open(chemin,newline='',encoding='utf-8') as f:
        for i,row in enumerate(csv.DictReader(f),2):
            ident=(row.get('id') or '').strip()
            try:
                instrument=(row.get('instrument') or '').strip()
                if not ident or not instrument: raise ValueError()
                quantite=int(row.get('quantite') or '')
                prix=Decimal(row.get('prix') or '')
                if not prix.is_finite() or prix<0: raise ValueError()
            except (ValueError,InvalidOperation):
                rejetes.append(i); continue
            item=[ident,instrument,quantite,str(prix.normalize())]
            if ident in seen:
                if item!=seen[ident]:rejetes.append(i)
                continue
            seen[ident]=item
            valides.append(item)
    return valides,rejetes
"""
def prep_9(r):put(r,'trades.csv',CSV9);put(r,'travail.py',START9)
def solve_9(r):put(r,'travail.py',SOLUTION9)
def wrong_9(r):put(r,'travail.py',SOLUTION9.replace('if ident in seen:','if instrument in seen:').replace('seen[ident]','seen[instrument]'))
def verify_9(r):
    # Decimal.normalize may produce exponent on 7 -> regular 7; strings preserve exactness.
    e=[[['T1','A',2,'98.5'],['T3','A',-1,'96'],['T5','D',1,'7']],[3,6]]
    check(run_function(r,'travail','nettoyer',[str(r/'trades.csv')]),e,'CSV original')
    with tempfile.TemporaryDirectory() as d:
        path=Path(d)/'autre.csv';path.write_text('id,instrument,quantite,prix\nA,X,1,0.10\nA,X,2,0.10\nB,X,-1,0.20\nC,Y,1,NaN\nD,Z,1\n')
        check(run_function(r,'travail','nettoyer',[str(path)]),[[['A','X',1,'0.1'],['B','X',-1,'0.2']],[3,5,6]],'CSV additionnel conflits et NaN')

DB10="""CREATE TABLE positions(id TEXT PRIMARY KEY, devise TEXT NOT NULL, valeur_centimes INTEGER NOT NULL);
INSERT INTO positions VALUES ('A','EUR',8000),('B','EUR',-4000),('C','USD',6000),('D','USD',2000),('E','JPY',-7000),('F','JPY',1000),('G','CHF',1000);
"""
START10="""SELECT devise, SUM(valeur_centimes) AS exposition
FROM positions WHERE ABS(valeur_centimes)>=5000
GROUP BY devise ORDER BY devise;
"""
SOLUTION10="""SELECT devise, SUM(valeur_centimes) AS exposition
FROM positions GROUP BY devise
HAVING ABS(SUM(valeur_centimes)) >= 5000 ORDER BY devise;
"""
def prep_10(r):put(r,'donnees.sql',DB10);put(r,'travail.sql',START10)
def solve_10(r):put(r,'travail.sql',SOLUTION10)
def wrong_10(r):put(r,'travail.sql',SOLUTION10.replace('ABS(SUM(valeur_centimes))','SUM(ABS(valeur_centimes))'))
def verify_10(r):
    with sqlite3.connect(':memory:') as con:
        con.executescript((r/'donnees.sql').read_text())
        q=(r/'travail.sql').read_text()
        check(con.execute(q).fetchall(),[('JPY',-6000),('USD',8000)],'exposition nette initiale')
        con.execute("INSERT INTO positions VALUES ('H','EUR',1000)")
        check(con.execute(q).fetchall(),[('EUR',5000),('JPY',-6000),('USD',8000)],'seuil inclusif')
