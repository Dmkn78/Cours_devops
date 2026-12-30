"""Rejeu local des vérifications du labo; toutes les mutations sont en répertoire temporaire."""
import argparse,json,os,shutil,subprocess,sys,tempfile
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('racine',nargs='?',type=Path,default=Path(__file__).parent);a=p.parse_args()
r=a.racine.resolve()
py=sys.executable
env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1')
checks=0
def run(label,args,expected=0,cwd=None):
    global checks
    q=subprocess.run([str(x) for x in args],cwd=cwd or r,env=env,capture_output=True,text=True,timeout=60)
    if q.returncode!=expected:
        raise RuntimeError(f'{label}: rc={q.returncode}, attendu {expected}\n{q.stdout}\n{q.stderr}')
    checks+=1
    print(f'{label}: rc={q.returncode} attendu={expected}')
def ver(label,script,*args,expected=0):
    run(label,[py,r/script,*args],expected)
with tempfile.TemporaryDirectory() as temp:
    t=Path(temp)
    ver('Machine rapport','0-machine/verifier_capacites.py')
    fake=t/'capacites.md';fake.write_text('# Incomplet\n')
    ver('Machine rapport incomplet','0-machine/verifier_capacites.py',fake,expected=1)
    ver('Obsidian structure','1-obsidian/outils/verifier_coffre.py')
    ver('Obsidian population','1-obsidian/essais/verifier_population.py')
    run('Obsidian 6 tests dont cas cassé',[py,'-m','unittest','-q','test_outils.py'],cwd=r/'1-obsidian/outils')
    for d in ('a-pull-request','b-issue','c-version','d-docker-hub','e-doc','f-pages'):
        ver('Captures '+d,'2-captures/verifier_captures.py',r/'2-captures'/d)
    d=t/'capture-fausse';shutil.copytree(r/'2-captures/a-pull-request',d)
    png=next((d/'captures').glob('*.png'));png.write_bytes(png.read_bytes()[:24])
    ver('Captures tronquées','2-captures/verifier_captures.py',d,expected=1)
    ver('Audit cours mesures','3-verification-cours/verifier_audit.py')
    d=t/'audit-faux';shutil.copytree(r/'3-verification-cours',d)
    f=d/'mesures.json';rows=json.loads(f.read_text());rows[0]['timestamps_s'].pop();f.write_text(json.dumps(rows))
    ver('Audit cours mesure amputée','3-verification-cours/verifier_audit.py',d,expected=1)
    git=t/'essai-git'
    ver('Git préparer','4-ateliers/01-git/preparer.py',git)
    ver('Git avant fusion','4-ateliers/01-git/verifier.py',git,expected=1)
    run('Git conflit réel',['git','-C',git,'merge','risque'],expected=1)
    ver('Git conflit non résolu','4-ateliers/01-git/verifier.py',git,expected=1)
    (git/'prix.py').write_text('TAUX = 0.03\nNOMINAL = 1000\nprint(NOMINAL / (1 + TAUX))\n')
    run('Git index',['git','-C',git,'add','prix.py'])
    run('Git fusion',['git','-C',git,'commit','-m','Réparation de labo'])
    ver('Git réparé','4-ateliers/01-git/verifier.py',git)
    for folder,file in (('4-ateliers/02-python','py'),('4-ateliers/03-sql','sql'),('5-finance/01-pricer','py'),('5-finance/02-courbe','py')):
        ver(folder+' départ',folder+'/verifier.py',r/folder/('depart.'+file),expected=1)
        ver(folder+' solution',folder+'/verifier.py',r/folder/('solution.'+file))
    for folder in ('5-finance/03-grecs','5-finance/04-swaps'):
        ver(folder+' départ',folder+'/verifier.py',r/folder/'depart.py',expected=1)
        ver(folder+' solution',folder+'/verifier.py',r/folder/'solution.py')
    ver('Risque non linéaire tableau et graphique','5-finance/05-risque/verifier.py')
    d=t/'risque-faux';d.mkdir()
    for nom in ('chocs.csv','chocs.png'):shutil.copy(r/'5-finance/05-risque'/nom,d/nom)
    f=d/'chocs.csv';ls=f.read_text().splitlines();items=ls[1].split(',');items[1]='0';ls[1]=','.join(items);f.write_text('\n'.join(ls)+'\n')
    ver('Risque non linéaire tableau faux','5-finance/05-risque/verifier.py',d,expected=1)
    for n in range(1,11):
        ver(f'Atelier complément {n:02}', '4-ateliers/atelier.py','test',str(n))
    for f,rc in (('OK',0),('CRITIQUE',2),('INVALIDE',4)):
        ver('Banc tuteur fixture '+f,'6-banc-llm/scorer.py',r/'6-banc-llm/CAS.json',r/f'6-banc-llm/FIXTURE_{f}.json',expected=rc)
ver('Banc tuteur 30 cas : stats et IC apparié','6-banc-llm/verifier30.py')
ver('Réserve Git Factory trace réelle','reserve/01-git-factory/verifier_factory.py')
ver('Réserve six ateliers système','reserve/04-systeme/verifier_systeme.py')
print(f'OK : {checks} commandes/contrôles attendus, dont cas négatifs; aucune preuve nouvelle de cluster ou de LLM réel.')
