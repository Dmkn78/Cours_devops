"""Six contrôles locaux sans accès réseau extérieur ni élévation de privilèges."""
import argparse,contextlib,json,os,socket,socketserver,subprocess,sys,tempfile,threading,time
from pathlib import Path
from http.server import ThreadingHTTPServer
from services import TCP,HTTP
D=Path(__file__).resolve().parent

def run(args,cwd=None,code=0):
    p=subprocess.run([str(x) for x in args],cwd=cwd,capture_output=True,text=True,timeout=10)
    assert p.returncode==code,f'{args[0]} rc={p.returncode}, attendu {code}: {p.stderr.strip()}'
    return p

def prepare_linux(root):
    d=root/'donnees';d.mkdir()
    (d/'positions.csv').write_text('id,devise,quantite\nT1,EUR,2\nT2,EURUSD,1\nT3,USD,-1\nT4,EUR,3\n')
    (root/'notes.txt').write_text('EUR dans commentaire\n')
def linux(root):
    prepare_linux(root)
    p=run(['grep','EUR','positions.csv'],cwd=root,code=2)
    assert 'No such file' in p.stderr
    print('Départ (mauvais chemin) : rc=2, No such file or directory')
    bad=run(['grep','EUR','donnees/positions.csv'],cwd=root).stdout.splitlines()
    assert bad!=['T1,EUR,2','T4,EUR,3'];print('Faux : grep contient EURUSD, pas seulement la devise EUR')
    good=run(['awk','-F,','$2=="EUR"','donnees/positions.csv'],cwd=root).stdout.splitlines()
    assert good==['T1,EUR,2','T4,EUR,3'];print('Solution : awk filtre la colonne devise, 2 lignes exactes')

def droits(root):
    f=root/'rapport.txt';f.write_text('position fictive\n');f.chmod(0)
    assert os.geteuid()!=0,'le test exige un utilisateur non-root'
    p=run(['cat',f],code=1);assert 'Permission denied' in p.stderr;print('Départ : cat refusé (Permission denied), rc=1')
    f.chmod(0o777);assert run(['cat',f]).stdout=='position fictive\n'
    assert f.stat().st_mode&0o777!=0o400;print('Faux : 777 lit le fichier mais donne trop de permissions')
    f.chmod(0o400);assert run(['cat',f]).stdout=='position fictive\n' and f.stat().st_mode&0o777==0o400
    print('Solution : lecture propriétaire seule (400), contenu correct')

def processus(root):
    p=subprocess.Popen(['sleep','60'])
    try:
        assert p.poll() is None
        a=run(['ps','-p',str(p.pid),'-o','comm=']).stdout.strip();assert a=='sleep'
        print('Départ : processus sleep local actif et identifié')
        run(['kill','-0',str(p.pid)]);assert p.poll() is None
        print('Faux : kill -0 rc=0 mais processus encore actif (sonde)')
        run(['kill',str(p.pid)]);rc=p.wait(timeout=3);assert rc<0 and p.poll() is not None
        print(f'Solution : seul PID du fils arrêté, wait rc={rc}')
    finally:
        if p.poll() is None:p.terminate();p.wait(timeout=3)

@contextlib.contextmanager
def serve(cls,handler):
    with cls(('127.0.0.1',0),handler) as s:
        th=threading.Thread(target=s.serve_forever,daemon=True);th.start()
        try:yield s.server_address[1]
        finally:s.shutdown();th.join(timeout=3)
def reseau(root):
    with serve(socketserver.ThreadingTCPServer,TCP) as port:
        # Un port lié mais non en écoute est un endpoint non prêt.
        with socket.socket() as nonready:
            nonready.bind(('127.0.0.1',0));badport=nonready.getsockname()[1]
            try:
                with socket.create_connection(('127.0.0.1',badport),timeout=2):pass
            except ConnectionRefusedError:print('Départ : connexion refusée sur un port sans listener')
            else:raise AssertionError('port non prêt accepté')
        with socket.socket() as s:
            try:s.bind(('127.0.0.1',port))
            except OSError as e:print('Faux : second bind refusé, errno',e.errno)
            else:raise AssertionError('port déjà occupé accepté')
        with socket.create_connection(('127.0.0.1',port),timeout=2) as c:
            c.sendall(b'PRIX\n');got=c.recv(1024)
        assert got==b'prix=98\n';print('Solution : bon port localhost, TCP reçu prix=98')

def http(root):
    with serve(ThreadingHTTPServer,HTTP) as port:
        base=f'http://127.0.0.1:{port}'
        p=run(['curl','-fsS','--max-time','3',base+'/absent'],code=22);print('Départ : curl -f sur route absente rc=22 (404)')
        p=run(['curl','-sS','--max-time','3','-w','\n%{http_code}',base+'/absent'])
        assert p.stdout.endswith('404');print('Faux : curl sans -f rc=0 malgré HTTP 404')
        p=run(['curl','-fsS','--max-time','3','-w','\n%{http_code}',base+'/prix'])
        payload,code=p.stdout.rsplit('\n',1);assert code=='200' and json.loads(payload)=={'prix':98}
        print('Solution : HTTP 200, JSON prix=98')
@contextlib.contextmanager
def api_server(path):
    # FastAPI/Uvicorn déjà présents; socket transmis à uvicorn pour éviter la course au port.
    import uvicorn,importlib.util
    spec=importlib.util.spec_from_file_location('api_labo',path);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
    with socket.socket() as sock:
        sock.bind(('127.0.0.1',0));sock.listen(128);port=sock.getsockname()[1]
        server=uvicorn.Server(uvicorn.Config(m.app,log_level='critical',lifespan='off'))
        th=threading.Thread(target=server.run,kwargs={'sockets':[sock]},daemon=True);th.start()
        base=f'http://127.0.0.1:{port}'
        try:
            for _ in range(50):
                q=subprocess.run(['curl','-fsS','--max-time','1',base+'/healthz'],capture_output=True)
                if q.returncode==0:break
                time.sleep(.05)
            else:raise AssertionError('API non prête')
            yield base
        finally:
            server.should_exit=True;th.join(timeout=5);assert not th.is_alive(),'serveur non arrêté'
def post(base,data):
    p=run(['curl','-sS','--max-time','3','-H','Content-Type: application/json','--data',json.dumps(data),'-w','\n%{http_code}',base+'/exposition'])
    body,code=p.stdout.rsplit('\n',1);return int(code),json.loads(body)
def api(root):
    with api_server(D/'06-api/depart.py') as base:
        status,body=post(base,{'quantite':-2,'prix_centimes':100})
        assert status==200 and body['valeur_centimes']==200;print('Départ : HTTP 200 mais mauvaise valeur signée +200')
        status,body=post(base,{'qty':-2,'prix_centimes':100})
        assert status==422;print('Faux : clé qty au lieu de quantite, vrai HTTP 422')
    with api_server(D/'06-api/solution.py') as base:
        for q,p in ((-2,100),(3,50),(0,100)):
            status,body=post(base,{'quantite':q,'prix_centimes':p})
            assert status==200 and body=={'valeur_centimes':q*p}
        assert post(base,{'qty':1,'prix_centimes':1})[0]==422
        print('Solution : trois positions signées HTTP 200 et contrat invalide HTTP 422')

ALL=[linux,droits,processus,reseau,http,api]
def main():
    p=argparse.ArgumentParser();p.add_argument('atelier',nargs='?',type=int,choices=range(1,7));a=p.parse_args()
    try:
        for i,fn in enumerate(ALL,1):
            if a.atelier and i!=a.atelier:continue
            print(f'=== Atelier {i}: {fn.__name__} ===')
            with tempfile.TemporaryDirectory() as d:fn(Path(d))
            print('OK : départ/erreur crédible/correction observés ; ressources nettoyées')
        return 0
    except Exception as e:print('ÉCHEC :',e);return 1
if __name__=='__main__':sys.exit(main())
