import argparse, importlib.util, tempfile
from decimal import Decimal
from pathlib import Path
p=argparse.ArgumentParser()
p.add_argument('fichier',type=Path)
a=p.parse_args()
try:
    spec=importlib.util.spec_from_file_location('exercice',a.fichier)
    mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
    with tempfile.TemporaryDirectory() as d:
        path=Path(d)/'donnees.csv'
        tests=[
            ('A,2,98.50\nB,3,101.25\nC,-1,96.00\n','404.75'),
            ('X,1,0.10\nY,2,0.20\nZ,-1,0.30\n','0.20'),
            ('','0'),
            ('X,-2,50.00\n','-100'),
        ]
        for data,expected in tests:
            path.write_text('instrument,quantite,prix\n'+data,encoding='utf-8')
            result=mod.valeur_portefeuille(path)
            assert isinstance(result,Decimal),f'type attendu Decimal, obtenu {type(result).__name__}'
            assert result==Decimal(expected),f'attendu {expected}, obtenu {result}'
    print('OK : 4 cas (positions longues/courtes, décimales, fichier vide, total négatif)')
except Exception as e:
    print(f'ÉCHEC : {type(e).__name__}: {e}')
    raise SystemExit(1)
