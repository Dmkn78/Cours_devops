"""Contrôleur des dix ateliers supplémentaires. N'agit que dans un dossier explicite de labo."""
import argparse,hashlib,json,shutil,sys,tempfile,subprocess
from pathlib import Path
import git_ateliers as G
MARKER='.labo-atelier'

def fun(n,kind):
    if n<=5:return getattr(G,f'{kind}_{n}')
    import python_sql_ateliers as P
    return getattr(P,f'{kind}_{n}')

def own(root,n):
    if root.is_symlink() or not root.is_dir() or not (root/MARKER).is_file() or (root/MARKER).read_text()!=str(n)+'\n':
        raise ValueError('dossier non reconnu comme cet atelier ; aucune modification')

def prepare(n,root):
    root.mkdir(exist_ok=False)
    (root/MARKER).write_text(str(n)+'\n')
    fun(n,'prep')(root)

def reset(n,root):
    own(root,n); shutil.rmtree(root); prepare(n,root)

def snapshot(root):
    """Empreinte sémantique : octets des fichiers utiles, références et reflog des dépôts.
    Exclut index/cache Git qui contiennent des métadonnées de filesystem."""
    records=[]
    for f in sorted(root.rglob('*')):
        rel=f.relative_to(root)
        if '.git' in rel.parts or '__pycache__' in rel.parts:continue
        if f.is_file():records.append((str(rel),hashlib.sha256(f.read_bytes()).hexdigest()))
        if f.is_dir() and (f/'.git').is_dir():
            for cmd in [('show-ref',),('reflog','--all','--format=%H%x09%gs'),('status','--porcelain'),('symbolic-ref','HEAD')]:
                q=G.git(f,*cmd,ok=False)
                records.append((str(rel)+' '+str(cmd),q.stdout.strip()))
    return hashlib.sha256(json.dumps(records,ensure_ascii=False).encode()).hexdigest()

def validate(n,root):
    own(root,n);fun(n,'verify')(root)

def test(n):
    def neg(label,root):
        p=subprocess.run([sys.executable,str(Path(__file__).resolve()),'verifier',str(n),str(root)],capture_output=True,text=True,timeout=60)
        assert p.returncode==1 and p.stdout.startswith('ÉCHEC'),label+' accepté à tort ou plantage non contrôlé'
        print(label+' : REFUSÉ rc=1 — '+p.stdout.strip())
    def pos(label,root):
        p=subprocess.run([sys.executable,str(Path(__file__).resolve()),'verifier',str(n),str(root)],capture_output=True,text=True,timeout=60)
        assert p.returncode==0 and p.stdout.startswith('OK'),label+' refusé : '+p.stdout+p.stderr
        print(label+' : OK rc=0')
    with tempfile.TemporaryDirectory() as d:
        root=Path(d)/'travail';prepare(n,root);baseline=snapshot(root)
        neg('Départ',root)
        fun(n,'wrong')(root);neg('Mauvaise réponse crédible',root)
        reset(n,root);assert snapshot(root)==baseline,'reset 1 différent'
        print('Reset 1 : identique (empreinte '+baseline[:16]+')')
        fun(n,'solve')(root);pos('Solution 1',root)
        reset(n,root);assert snapshot(root)==baseline,'reset 2 différent'
        print('Reset 2 : identique (empreinte '+baseline[:16]+')')
        fun(n,'solve')(root);pos('Solution 2',root)
    print(f'Atelier {n:02} : OK — deux refus, deux resets et deux solutions contrôlés')

def main():
    p=argparse.ArgumentParser()
    p.add_argument('action',choices=['preparer','verifier','corriger','faux','reset','test'])
    p.add_argument('atelier',type=int,choices=range(1,11))
    p.add_argument('dossier',nargs='?',type=Path);a=p.parse_args()
    try:
        if a.action=='test': test(a.atelier);return 0
        if a.dossier is None: raise ValueError('indiquer un dossier de travail distinct')
        root=a.dossier.absolute()
        if a.action=='preparer':prepare(a.atelier,root)
        elif a.action=='reset':reset(a.atelier,root)
        elif a.action=='verifier':validate(a.atelier,root)
        else:
            own(root,a.atelier);fun(a.atelier, 'solve' if a.action=='corriger' else 'wrong')(root)
        print('OK : '+a.action);return 0
    except Exception as e:
        print('ÉCHEC : '+str(e));return 1
if __name__=='__main__':sys.exit(main())
