"""Essais de robustesse reproductibles, dans un répertoire temporaire."""
from pathlib import Path
import tempfile,subprocess,sys,time,json,shutil,os
from fabriquer_coffre import fabriquer
ROOT=Path(__file__).resolve().parents[1]
VER=ROOT/"outils/verifier_coffre.py"
def verifier(p):
    t=time.perf_counter();r=subprocess.run([sys.executable,str(VER),str(p)],capture_output=True,text=True)
    return r.returncode,round(time.perf_counter()-t,3),r.stdout
def git(p,*args,ok=0):
    env={**os.environ,"GIT_CONFIG_GLOBAL":"/dev/null","GIT_CONFIG_NOSYSTEM":"1"}
    r=subprocess.run(["git","-C",str(p),*args],env=env,capture_output=True,text=True)
    assert r.returncode==ok,(args,r.returncode,r.stderr,r.stdout)
    return (r.stdout+r.stderr).strip()
def main():
    with tempfile.TemporaryDirectory() as td:
        d=Path(td)
        for n in (200,2000,10000):
            p=d/f"n{n}";fabriquer(p,n);rc,t,out=verifier(p);print(f"Échelle {n} : {t} s, rc={rc}, {out.strip()}")
        p=d/"renommer";shutil.copytree(ROOT/"coffre",p)
        n=max((n for n in (p/"notions").glob("*.md")),key=lambda n:sum(x.read_text().count("[["+n.stem) for x in p.rglob("*.md")))
        print("Renommage :",n.stem)
        q=n.with_name("Nouveau.md");n.rename(q);rc,t,out=verifier(p);print(rc,t,out.strip());q.rename(n);print("Restauré :",verifier(p)[:2])
        p=d/"titres";fabriquer(p,3)
        n=p/"Note-00000.md";q=p/"L'été à Paris.md";n.rename(q)
        for f in p.glob("*.md"):f.write_text(f.read_text().replace("[[Note-00000]]","[[L'été à Paris|alias]]"))
        print("Accent apostrophe espace :",verifier(p))
        q.rename(p/"L'été # Paris.md");print("Dièse :",verifier(p))
        repo=d/"git";repo.mkdir();git(repo,"init","-b","base");git(repo,"config","user.name","Atelier");git(repo,"config","user.email","atelier@example.invalid")
        for nom,initial,a,b,fix in [
            ("note.md","# Note\nTaux : 2 %\n","# Note\nTaux : 3 %\n","# Note\nTaux : 4 %\n","# Note\nDeux scénarios : 3 % et 4 %\n"),
            ("carte.canvas",'{"nodes": [{"id":"n","type":"text","x":0,"y":0,"width":200,"height":100,"text":"base"}],"edges":[]}\n','{"nodes": [{"id":"n","type":"text","x":0,"y":0,"width":200,"height":100,"text":"A"}],"edges":[]}\n','{"nodes": [{"id":"n","type":"text","x":0,"y":0,"width":200,"height":100,"text":"B"}],"edges":[]}\n','{"nodes": [{"id":"n","type":"text","x":0,"y":0,"width":200,"height":100,"text":"A et B"}],"edges":[]}\n')]:
            f=repo/nom;f.write_text(initial);git(repo,"add",nom);git(repo,"commit","-m","départ "+nom)
            git(repo,"switch","-c","a-"+nom);f.write_text(a);git(repo,"commit","-am","A")
            git(repo,"switch","base");git(repo,"switch","-c","b-"+nom);f.write_text(b);git(repo,"commit","-am","B");t=time.perf_counter()
            msg=git(repo,"merge","a-"+nom,ok=1);print("Conflit",nom,msg,f.read_text())
            f.write_text(fix);git(repo,"add",nom);git(repo,"commit","-m","Résolution")
            if nom.endswith(".canvas"):json.loads(f.read_text())
            assert not git(repo,"status","--porcelain")
            print("Réparation :",nom,"rc=0, état propre",round(time.perf_counter()-t,3),"s")
            git(repo,"switch","base")
if __name__=="__main__":main()
