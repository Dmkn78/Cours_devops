import argparse,socket
p=argparse.ArgumentParser();p.add_argument('port',type=int);a=p.parse_args()
with socket.create_connection(('127.0.0.1',a.port),timeout=2) as s:
    s.sendall(b'PRIX\n')
    print(s.recv(1024).decode().strip())
