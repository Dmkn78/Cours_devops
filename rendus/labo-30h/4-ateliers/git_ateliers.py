"""Git fictif : aucun accès à un dépôt distant ou aux branches du cours."""
from pathlib import Path
import os, subprocess

GIT_ENV=dict(os.environ,GIT_AUTHOR_DATE='2026-01-01T10:00:00+00:00',GIT_COMMITTER_DATE='2026-01-01T10:00:00+00:00',GIT_CONFIG_NOSYSTEM='1',GIT_CONFIG_GLOBAL=os.devnull,GIT_TERMINAL_PROMPT='0',LC_ALL='C')
def git(d,*args,ok=True):
    p=subprocess.run(['git','-C',str(d),*args],env=GIT_ENV,text=True,capture_output=True,timeout=30)
    if ok and p.returncode:raise RuntimeError('git '+' '.join(args)+': '+p.stderr.strip())
    return p

def put(d,name,s): (d/name).write_text(s,encoding='utf-8')
def init(d):
    d.mkdir(exist_ok=True)
    git(d,'init','-b','main');git(d,'config','user.name','Labo fictif');git(d,'config','user.email','labo@example.invalid');git(d,'config','commit.gpgsign','false')
def commit(d,msg,*files):
    git(d,'add',*files);git(d,'commit','-m',msg)
    return git(d,'rev-parse','HEAD').stdout.strip()
def clean(d):return not git(d,'status','--porcelain').stdout.strip()
def tracked(d):return set(git(d,'ls-files').stdout.splitlines())
def head(d):return git(d,'rev-parse','HEAD').stdout.strip()

def prep_1(root):
    d=root/'repo';init(d)
    put(d,'README.md','# Portefeuille fictif\n');put(d,'valorisation.py','print(100 * 0.98)\n');put(d,'sortie.tmp','98.0\n')
def solve_1(root):
    d=root/'repo';put(d,'.gitignore','*.tmp\n');commit(d,'Initial : portefeuille fictif','README.md','valorisation.py','.gitignore')
def wrong_1(root):
    d=root/'repo';put(d,'.gitignore','*.tmp\n');git(d,'add','-f','sortie.tmp');commit(d,'Initial : tout ranger','README.md','valorisation.py','.gitignore')
def verify_1(root):
    d=root/'repo'
    assert git(d,'rev-parse','--verify','HEAD',ok=False).returncode==0,'aucun premier commit'
    assert git(d,'branch','--show-current').stdout.strip()=='main','branche locale main attendue'
    assert tracked(d)=={'README.md','valorisation.py','.gitignore'},'suivre les sources et .gitignore seulement, pas sortie.tmp'
    assert (d/'sortie.tmp').exists() and git(d,'check-ignore','sortie.tmp',ok=False).returncode==0,'sortie.tmp doit rester locale et ignorée'
    assert clean(d),'dépôt sale après commit'

def prep_2(root):
    for name in ('restore','revert','reset'):
        d=root/name;init(d);put(d,'taux.txt','0.02\n');base=commit(d,'Taux de référence','taux.txt')
        if name=='restore':put(d,'taux.txt','0.20\n')
        else:
            put(d,'taux.txt','0.20\n');bad=commit(d,'Taux erroné','taux.txt')
            if name=='revert':put(root,'commit-partage.txt',bad+'\n')
        put(root,f'{name}-base.txt',base+'\n')
def solve_2(root):
    git(root/'restore','restore','taux.txt')
    git(root/'revert','revert','--no-edit','HEAD')
    git(root/'reset','reset','--hard','HEAD^')
def wrong_2(root):
    # La valeur redevient correcte mais le commit simulé partagé a disparu de la branche.
    git(root/'restore','restore','taux.txt')
    git(root/'revert','reset','--hard','HEAD^')
    git(root/'reset','reset','--hard','HEAD^')
def verify_2(root):
    for name in ('restore','revert','reset'):
        d=root/name;base=(root/f'{name}-base.txt').read_text().strip()
        assert (d/'taux.txt').read_text()=='0.02\n',f'{name}: taux de référence non restauré'
        assert clean(d),f'{name}: dépôt encore sale'
        if name in ('restore','reset'):assert head(d)==base,f'{name}: historique cible inattendu'
        else:
            bad=(root/'commit-partage.txt').read_text().strip()
            assert git(d,'merge-base','--is-ancestor',bad,'HEAD',ok=False).returncode==0,'revert: le commit partagé doit rester ancêtre'
            assert head(d)!=bad and git(d,'rev-list','--count','HEAD').stdout.strip()=='3','revert: créer une nouvelle annulation, sans effacer le commit ancien'

def prep_3(root):
    d=root/'repo';init(d);put(d,'prix.txt','100\n');commit(d,'Prix initial','prix.txt')
    put(d,'prix.txt','98\n');commit(d,'Prix contrôlé à retrouver','prix.txt')
    git(d,'reset','--hard','HEAD^')
def solve_3(root):
    print(git(root/'repo','reflog','--oneline').stdout.strip())
    git(root/'repo','branch','recupere','HEAD@{1}')
def wrong_3(root):
    d=root/'repo';git(d,'switch','-c','recupere');put(d,'prix.txt','98\n');commit(d,'Recréation approximative','prix.txt');git(d,'switch','main')
def verify_3(root):
    d=root/'repo'
    assert git(d,'rev-parse','--verify','recupere',ok=False).returncode==0,'branche recupere absente'
    # L'objet recherché doit être celui précédant la perte, identifiable par message.
    candidates=git(d,'reflog','--all','--format=%H%x09%gs').stdout.splitlines()
    exact={x.split('\t',1)[0] for x in candidates if x.endswith('commit: Prix contrôlé à retrouver')}
    assert len(exact)==1,'objet historique attendu introuvable'
    assert git(d,'rev-parse','recupere').stdout.strip() in exact,'récupérer le commit exact, pas recréer le fichier'
    assert git(d,'show','recupere:prix.txt').stdout=='98\n','contenu du commit retrouvé incorrect'
    assert git(d,'branch','--show-current').stdout.strip()=='main' and clean(d),'main du labo doit rester propre'

def prep_4(root):
    d=root/'repo';init(d)
    put(d,'test_prix.py','import subprocess,sys\nr=subprocess.check_output([sys.executable,"prix.py"],text=True)\nassert float(r)==98.0,"prix attendu 98"\n')
    for i in range(1,21):
        put(d,'prix.py',f'# version {i:02}\nprint({98 if i<13 else 99}.0)\n')
        h=commit(d,f'Version {i:02}','prix.py','test_prix.py')
        if i==1:git(d,'tag','bon',h)
    git(d,'tag','mauvais')
def solve_4(root):
    d=root/'repo';git(d,'bisect','start','mauvais','bon')
    q=git(d,'bisect','run','python3','test_prix.py',ok=False)
    print(q.stdout.strip())
    assert q.returncode==0 and ('first bad commit' in q.stdout or "first 'bad' commit" in q.stdout),'bisect n’a pas identifié le premier mauvais commit'
    put(root,'reponse.txt',git(d,'rev-parse','HEAD').stdout)
    git(d,'bisect','reset')
def wrong_4(root):
    d=root/'repo';put(root,'reponse.txt',git(d,'rev-parse','mauvais').stdout)
def verify_4(root):
    d=root/'repo'
    assert (root/'reponse.txt').exists(),'indiquer le SHA trouvé par bisect dans reponse.txt'
    assert git(d,'rev-list','--count','mauvais').stdout.strip()=='20','historique incomplet'
    first=git(d,'rev-list','--reverse','mauvais').stdout.splitlines()[12]
    assert (root/'reponse.txt').read_text().strip()==first,'ce SHA n’est pas le premier commit fautif parmi 20'
    assert git(d,'branch','--show-current').stdout.strip()=='main' and clean(d),'terminer avec git bisect reset'

def prep_5(root):
    d=root/'repo';init(d);put(d,'config-demo.txt','EXEMPLE_PUBLIC_NON_SECRET=simulation\n');put(d,'calcul.py','print(98.0)\n');h=commit(d,'Simulation : fichier de configuration fictif','config-demo.txt','calcul.py')
    put(root,'initial.txt',h+'\n')
def solve_5(root):
    d=root/'repo';put(d,'.gitignore','config-demo.txt\n');git(d,'rm','--cached','config-demo.txt');commit(d,'Ne plus suivre la configuration fictive','.gitignore')
def wrong_5(root):
    d=root/'repo';put(d,'.gitignore','config-demo.txt\n');commit(d,'Ignore ajouté seul','.gitignore')
def verify_5(root):
    d=root/'repo';h=(root/'initial.txt').read_text().strip()
    assert 'config-demo.txt' not in tracked(d),'gitignore ne retire pas un fichier déjà suivi : retirer de l’index'
    assert (d/'config-demo.txt').exists(),'le fichier local doit rester présent'
    assert git(d,'check-ignore','config-demo.txt',ok=False).returncode==0,'ignorer le fichier local'
    assert 'EXEMPLE_PUBLIC_NON_SECRET' in git(d,'show',h+':config-demo.txt').stdout,'l’ancien commit conserve le faux secret'
    assert git(d,'merge-base','--is-ancestor',h,'HEAD',ok=False).returncode==0 and clean(d),'garder l’historique ; déposer la correction'
