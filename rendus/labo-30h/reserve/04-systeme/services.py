"""Services de démo sur boucle locale uniquement, données fictives."""
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
import argparse,json,socketserver
class TCP(socketserver.BaseRequestHandler):
    def handle(self):
        data=self.request.recv(1024)
        self.request.sendall(b'prix=98\n' if data==b'PRIX\n' else b'ERREUR\n')
class HTTP(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path=='/healthz':self.send_json(200,{'ok':True})
        elif self.path=='/prix':self.send_json(200,{'prix':98})
        else:self.send_json(404,{'erreur':'route inconnue'})
    def send_json(self,code,body):
        b=json.dumps(body).encode();self.send_response(code);self.send_header('Content-Type','application/json');self.send_header('Content-Length',str(len(b)));self.end_headers();self.wfile.write(b)
    def log_message(self,*args):pass
def main():
    p=argparse.ArgumentParser();p.add_argument('mode',choices=('tcp','http'));p.add_argument('--port',type=int,default=0);a=p.parse_args()
    cls=socketserver.ThreadingTCPServer if a.mode=='tcp' else ThreadingHTTPServer
    with cls(('127.0.0.1',a.port),TCP if a.mode=='tcp' else HTTP) as s:
        print(f'127.0.0.1:{s.server_address[1]}',flush=True)
        try:s.serve_forever()
        except KeyboardInterrupt:pass
if __name__=='__main__':main()
