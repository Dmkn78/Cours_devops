import argparse,sqlite3
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('requete',type=Path);a=p.parse_args()
with sqlite3.connect(':memory:') as con:
    con.executescript(Path(__file__).with_name('donnees.sql').read_text())
    for row in con.execute(a.requete.read_text()): print(row)
