"""Rejoue huit vraies commandes dans deux dépôts locaux jetables, jamais un serveur."""
import argparse,json,os,re,subprocess,tempfile
from pathlib import Path
ENV=dict(os.environ,GIT_CONFIG_NOSYSTEM='1',GIT_CONFIG_GLOBAL=os.devnull,GIT_AUTHOR_DATE='2026-01-02T10:00:00+00:00',GIT_COMMITTER_DATE='2026-01-02T10:00:00+00:00',GIT_TERMINAL_PROMPT='0',LC_ALL='C')
def run(cwd,*args,ok=True):
    p=subprocess.run(['git','-C',str(cwd),*args],env=ENV,capture_output=True,text=True,timeout=20)
    if ok and p.returncode:raise RuntimeError('git '+' '.join(args)+': '+p.stderr)
    return p
def val(cwd,*args):
    p=run(cwd,*args,ok=False)
    return p.stdout.strip() if p.returncode==0 else None
def who(d):
    run(d,'config','user.name','Labo fictif');run(d,'config','user.email','labo@example.invalid');run(d,'config','commit.gpgsign','false')
def replay():
    with tempfile.TemporaryDirectory() as tmp:
        base=Path(tmp);w=base/'travail';w.mkdir();remote=base/'distant.git';remote.mkdir()
        run(remote,'init','--bare','-b','main')
        (w/'prix.py').write_text('print(98.0)\n')
        rows=[]
        def state():
            return {'dossier':(w/'prix.py').read_text().strip(),'index':val(w,'show',':prix.py'),'local':val(w,'rev-parse','--short','HEAD'),'local_contenu':val(w,'show','HEAD:prix.py'),'suivi_distant':val(w,'rev-parse','--short','refs/remotes/origin/main'),'distant':val(remote,'rev-parse','--short','refs/heads/main'),'distant_contenu':val(remote,'show','refs/heads/main:prix.py'),'statut':val(w,'status','--short'),'origine':val(w,'remote','get-url','origin')}
        def step(cmd,args,desc,focus,check,pre=None,after=None):
            if pre:pre()
            b=state();p=run(w,*args)
            if after:after()
            a=state();assert check(b,a),f'effet non démontré : {cmd}'
            raw=(p.stdout+p.stderr).strip().replace(str(base),'[labo]')
            rows.append({'commande':cmd,'description':desc,'avant':b,'apres':a,'focus':focus,'sortie':raw or '(aucune sortie, code retour 0)','rc':p.returncode})
        step('git init -b main',('init','-b','main'),'Crée les métadonnées du dépôt local ; ne versione aucun fichier.',['local'],lambda b,a:b['statut'] is None and a['statut']=='?? prix.py' and a['local'] is None,after=lambda:who(w))
        step('git status --short',('status','--short'),'Observe ce qui n’est pas suivi ; ne modifie aucun état.',['dossier'],lambda b,a:b==a and a['statut']=='?? prix.py')
        step('git add prix.py',('add','prix.py'),'Copie le contenu actuel vers l’index ; le dépôt n’a toujours aucun commit.',['dossier','index'],lambda b,a:b['index'] is None and a['index']==a['dossier'] and a['local'] is None)
        step('git commit -m "Prix initial"',('commit','-m','Prix initial'),'Fige le contenu de l’index en un commit local ; rien n’est encore sur le dépôt distant.',['index','local'],lambda b,a:b['local'] is None and a['local_contenu']==b['index'] and a['local'] and a['distant'] is None)
        step('git remote add origin ../distant.git',('remote','add','origin','../distant.git'),'Enregistre l’adresse du distant de test ; aucune donnée transférée.',['local','distant'],lambda b,a:b['origine'] is None and a['origine']=='../distant.git' and a['distant'] is None)
        step('git push -u origin main',('push','-u','origin','main'),'Envoie le commit local vers le dépôt bare, crée la branche distante et son suivi.',['local','distant'],lambda b,a:b['distant'] is None and a['distant']==a['local']==a['suivi_distant'] and a['distant_contenu']==a['local_contenu'])
        def edit(): (w/'prix.py').write_text('print(99.0)\n')
        step('git restore prix.py',('restore','prix.py'),'Une modification de prix à 99 est faite avant la commande. Restore remet le fichier à l’état de l’index sans modifier l’historique.',['dossier','index'],lambda b,a:b['dossier']=='print(99.0)' and a['dossier']==a['index']=='print(98.0)' and b['local']==a['local'] and b['distant']==a['distant'],pre=edit)
        def collegue():
            c=base/'collegue';run(base,'clone','distant.git','collegue');who(c);(c/'prix.py').write_text('print(97.0)\n');run(c,'add','prix.py');run(c,'commit','-m','Prix fictif révisé');run(c,'push','origin','main')
        step('git fetch origin',('fetch','origin'),'Un collègue fictif a poussé un prix 97. Fetch actualise la référence locale de suivi ; il ne fusionne ni le commit local ni le dossier de travail.',['distant','local'],lambda b,a:b['distant']!=b['suivi_distant'] and a['suivi_distant']==a['distant'] and a['local']==b['local'] and a['dossier']==b['dossier'],pre=collegue)
        assert len(rows)==8
        return rows
def check_trace(rows):
    assert len(rows)==8,'huit commandes attendues'
    assert all(r['rc']==0 for r in rows),'commande non réussie'
    assert rows[2]['apres']['index']=='print(98.0)' and rows[2]['apres']['local'] is None,'add n’est pas commit'
    assert rows[3]['apres']['distant'] is None and rows[3]['apres']['local_contenu']=='print(98.0)','commit local'
    assert rows[5]['apres']['local']==rows[5]['apres']['distant'],'push non prouvé'
    assert rows[7]['apres']['local']!=rows[7]['apres']['suivi_distant'],'fetch ne fusionne pas'
def main():
    p=argparse.ArgumentParser();p.add_argument('--generer',action='store_true');p.add_argument('--html',type=Path,default=Path(__file__).with_name('GIT-FACTORY.html'));a=p.parse_args()
    rows=replay();check_trace(rows)
    html=a.html.read_text()
    if a.generer:
        html,n=re.subn(r'(?m)^const TRACE = .*;$',lambda _: 'const TRACE = '+json.dumps(rows,ensure_ascii=False)+';',html)
        assert n==1,'emplacement de trace absent';a.html.write_text(html)
    match=re.search(r'(?m)^const TRACE = (.*);$',html)
    assert match,'trace HTML absente'
    embedded=json.loads(match.group(1));check_trace(embedded);assert embedded==rows,'trace affichée différente du rejeu réel'
    # Contre-épreuve sur une copie d'état: simuler un fetch qui aurait fusionné.
    fake=json.loads(json.dumps(rows));fake[7]['apres']['local']=fake[7]['apres']['suivi_distant']
    try:check_trace(fake)
    except AssertionError as e:print('Trace fausse refusée :',e)
    else:raise AssertionError('trace fausse acceptée')
    for row in rows:print(row['commande'],'rc=0')
    print('OK : 8 commandes Git réelles, trace HTML identique au rejeu, cas faux refusé')
if __name__=='__main__':main()
