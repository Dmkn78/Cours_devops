"""Contrôle la structure et agrège les annotations; pas de juge automatique du sens."""
import argparse,json
from pathlib import Path
p=argparse.ArgumentParser()
p.add_argument('cas',type=Path);p.add_argument('annotations',type=Path);a=p.parse_args()
def index_unique(items, key='id'):
    ids=[x[key] for x in items]
    if len(set(ids))!=len(ids):raise ValueError('identifiant dupliqué')
    return dict(zip(ids,items))
try:
    spec=json.loads(a.cas.read_text()); run=json.loads(a.annotations.read_text())
    origine=run['provenance']
    if origine not in ('fixture','modèle_réel'): raise ValueError('provenance obligatoire')
    if origine=='fixture' and run['modele'] is not None:raise ValueError('fixture étiquetée comme modèle')
    if origine=='modèle_réel' and not str(run.get('modele') or '').strip():raise ValueError('modèle non identifié')
    if not str(run.get('configuration') or '').strip():raise ValueError('configuration manquante')
    refs=index_unique(spec['cas']); obs=index_unique(run['cas'])
    if refs.keys()!=obs.keys():raise ValueError('cas manquants ou supplémentaires')
    passes=fails=unknown=0;crit=[];detail=[]
    for cid,ref in refs.items():
        row=obs[cid]
        if not isinstance(row['reponse'],str) or not row['reponse'].strip():raise ValueError(f'{cid}: réponse manquante')
        checks=index_unique(ref['criteres']); got=index_unique(row['criteres'])
        if checks.keys()!=got.keys():raise ValueError(f'{cid}: critères incomplets')
        result=[]
        for k,r in checks.items():
            c=got[k];s=c['statut']
            if s not in ('PASS','FAIL','UNKNOWN'):raise ValueError(f'{cid}/{k}: statut invalide')
            if not all(isinstance(c.get(n),str) and c[n].strip() for n in ('preuve','justification')):
                raise ValueError(f'{cid}/{k}: preuve/justification manquante')
            passes+=s=='PASS';fails+=s=='FAIL';unknown+=s=='UNKNOWN'
            if r['critique'] and s=='FAIL':crit.append(f'{cid}/{k}')
            result.append(f'{k}={s}')
        detail.append(f'{cid}: '+', '.join(result))
    status='ÉCHEC CRITIQUE' if crit else ('INCOMPLET' if unknown else ('À REVOIR' if fails else 'OK'))
    print('PROVENANCE:',origine)
    for line in detail:print(line)
    print(f'PASS={passes} FAIL={fails} UNKNOWN={unknown}; critiques={crit}; statut={status}')
    if origine=='fixture':print('AUCUN MODÈLE ÉVALUÉ : contrôle du scoreur seulement')
    # Un échec critique ou une annotation incomplète doit être visible au code retour.
    raise SystemExit(2 if crit else 3 if unknown else 1 if fails else 0)
except (ValueError,KeyError,TypeError,OSError) as e:
    print('ANNOTATION INVALIDE :',e)
    raise SystemExit(4)
