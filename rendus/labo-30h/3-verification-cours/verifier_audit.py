"""Contrôle structurel des mesures et du relevé; ne valide pas les appréciations humaines."""
import argparse,json,math
from pathlib import Path
p=argparse.ArgumentParser()
p.add_argument('dossier',nargs='?',type=Path,default=Path(__file__).parent)
a=p.parse_args()
try:
    d=a.dossier
    rows=json.loads((d/'mesures.json').read_text())
    assert len(rows)==16, '16 chapitres attendus'
    assert [r['chapitre'] for r in rows]==list(range(1,17)), 'ordre des chapitres'
    for r in rows:
        t=list(range(0,math.ceil(r['duration_ffprobe']),5))
        assert r['timestamps_s']==t and r['images']==len(t), f"échantillonnage incomplet {r['chapitre']}"
        assert abs(r['duration_ffprobe']-r['duration_json'])<.1, 'durée discordante'
        assert r['width']>0 and r['height']>0 and r['audio'] is True, 'média incomplet'
    assert sum(r['images'] for r in rows)==174, '174 images attendues à cette révision'
    for file in ('AUDIT.md','REPRODUCTION.md','auditer_videos.py','proposition.patch'):
        assert (d/file).stat().st_size>100, f'{file} absent ou vide'
    print('OK : 16 chapitres, 174 horodatages, durées et pièces de contrôle')
except (AssertionError,OSError,ValueError,KeyError,TypeError) as e:
    print('ÉCHEC :',e)
    raise SystemExit(1)
