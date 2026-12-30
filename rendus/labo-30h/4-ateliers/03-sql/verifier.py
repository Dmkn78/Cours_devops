import argparse,sqlite3
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('requete',type=Path);a=p.parse_args()
query=a.requete.read_text()
try:
    with sqlite3.connect(':memory:') as con:
        con.executescript(Path(__file__).with_name('donnees.sql').read_text())
        expected=[('A',19700),('B',30375),('C',-9600),('D',None)]
        actual=con.execute(query).fetchall()
        assert actual==expected,f'attendu {expected}, obtenu {actual}'
        con.execute("INSERT INTO cours VALUES ('A','2026-12-31',10000)")
        con.execute("INSERT INTO positions VALUES ('E',-2)")
        con.execute("INSERT INTO cours VALUES ('E','2026-12-01',50)")
        expected=[('A',20000),('B',30375),('C',-9600),('D',None),('E',-100)]
        actual=con.execute(query).fetchall()
        assert actual==expected,f'après modification, attendu {expected}, obtenu {actual}'
    print('OK : une ligne par position, dernier cours par instrument et cours absent explicite')
except (sqlite3.Error,AssertionError) as e:
    print('ÉCHEC :',e)
    raise SystemExit(1)
