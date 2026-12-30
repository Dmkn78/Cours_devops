"""Agrégation descriptive de notes humaines sur 30 cas appariés. Fixtures uniquement."""
import argparse,json,math,statistics,sys
from collections import Counter
from pathlib import Path
CLES=('exactitude','erreur_reperee','solution_pas_trop_vite','clarte','question_utile')
DOMAINES={'Git et Docker':10,'Python':10,'Finance':10}
T29=2.045229642132703 # t_0.975, 29 ddl ; n fixé à 30 paires
def unique(rows):
    if not isinstance(rows,list):raise ValueError('liste attendue')
    result={}
    for x in rows:
        k=x['id']
        if k in result:raise ValueError(f'identifiant dupliqué : {k}')
        result[k]=x
    return result
def load_spec(path):
    s=json.loads(Path(path).read_text());refs=unique(s['cas'])
    if len(refs)!=30 or Counter(x['domaine'] for x in refs.values())!=DOMAINES:raise ValueError('30 cas, 10 par domaine requis')
    if set(s['criteres'])!=set(CLES):raise ValueError('5 critères attendus')
    for k,row in refs.items():
        if not (row['eleve'].strip() and row['cible'].strip()):raise ValueError(f'{k} : erreur élève ou cible absente')
        if not row['critiques'] or not set(row['critiques'])<=set(CLES):raise ValueError(f'{k}: critères critiques invalides')
    return refs
def load_run(path,refs):
    r=json.loads(Path(path).read_text())
    if r['provenance']!='fixture':raise ValueError('seules les réponses fabriquées sont autorisées ici')
    if not r['nom'].strip() or not r['configuration'].strip():raise ValueError('nom/configuration absents')
    y=unique(r['cas'])
    if y.keys()!=refs.keys():raise ValueError('cas manquants ou supplémentaires')
    scores={};critical=[];crit_totals={k:[] for k in CLES}
    for cid,ref in refs.items():
        row=y[cid]
        if not row['reponse'].strip():raise ValueError(f'{cid} : réponse absente')
        notes=unique(row['notes'])
        if set(notes)!=set(CLES):raise ValueError(f'{cid} : cinq notes requises')
        for k,x in notes.items():
            n=x['note']
            if type(n) is not int or n not in (0,1,2):raise ValueError(f'{cid}/{k} : note 0,1,2 obligatoire')
            if not x['preuve'].strip() or not x['justification'].strip():raise ValueError(f'{cid}/{k} : preuve/justification absente')
            if n==0 and k in ref['critiques']:critical.append(f'{cid}/{k}')
            crit_totals[k].append(n)
        scores[cid]=sum(x['note'] for x in notes.values())
    v=list(scores.values())
    return {'nom':r['nom'],'provenance':'fixture','moyenne_sur_10':statistics.mean(v),'ecart_type_echantillon':statistics.stdev(v),'moyenne_par_critere_sur_2':{k:statistics.mean(x) for k,x in crit_totals.items()},'scores':scores,'echecs_critiques':critical}
def comparer(A,B):
    if A['scores'].keys()!=B['scores'].keys():raise ValueError('paires non alignées')
    diff={k:A['scores'][k]-B['scores'][k] for k in A['scores']}
    v=list(diff.values())
    if len(v)!=30:raise ValueError('30 paires requises')
    mean=statistics.mean(v);sd=statistics.stdev(v);marge=T29*sd/math.sqrt(30)
    return {'sens':'A - B','difference_cas_par_cas':diff,'difference_moyenne':mean,'ecart_type_differences':sd,'ic95_t_apparie':[mean-marge,mean+marge],'ddl':29,'contient_zero':mean-marge<=0<=mean+marge}
def main():
    p=argparse.ArgumentParser();p.add_argument('cas',type=Path);p.add_argument('a',type=Path);p.add_argument('b',nargs='?',type=Path);p.add_argument('--json',action='store_true');a=p.parse_args()
    try:
        refs=load_spec(a.cas);A=load_run(a.a,refs);result={'A':A}
        if a.b:
            B=load_run(a.b,refs);result.update(B=B,comparaison=comparer(A,B))
        if a.json:print(json.dumps(result,ensure_ascii=False,indent=2))
        else:
            print('RÉPONSES FABRIQUÉES, AUCUN MODÈLE ÉVALUÉ')
            for k in ('A','B'):
                if k not in result:continue
                x=result[k];print(f"{k} ({x['nom']}) : moyenne {x['moyenne_sur_10']:.4f}/10 ; écart-type {x['ecart_type_echantillon']:.4f}")
                print('Échecs critiques :',', '.join(x['echecs_critiques']) or 'aucun')
            if a.b:
                c=result['comparaison']
                print('Différence cas par cas A−B :',', '.join(f'{k}={v:+}' for k,v in c['difference_cas_par_cas'].items()))
                print(f"Différence moyenne {c['difference_moyenne']:.4f} ; écart-type {c['ecart_type_differences']:.4f} ; IC95 % [{c['ic95_t_apparie'][0]:.4f}, {c['ic95_t_apparie'][1]:.4f}]")
                print('Zéro dans intervalle :',c['contient_zero'])
        return 2 if any(result[k]['echecs_critiques'] for k in ('A','B') if k in result) else 0
    except (ValueError,TypeError,KeyError,OSError,AttributeError) as e:
        print('ANNOTATION INVALIDE :',e);return 4
if __name__=='__main__':sys.exit(main())
