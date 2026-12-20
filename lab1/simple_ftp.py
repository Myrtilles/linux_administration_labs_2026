import socket,threading,os
ROOT="/home/ftpuser/backups"
def h(c):
 c.sendall(b"220 OK\r\n");p=None
 while 1:
  d=c.recv(1024)
  if not d:break
  s=d.decode(errors="ignore").strip();u=s.upper()
  if u.startswith("USER"):c.sendall(b"331 OK\r\n")
  elif u.startswith("PASS"):c.sendall(b"230 OK\r\n")
  elif u.startswith("EPSV"):p=socket.socket();p.bind(("0.0.0.0",0));p.listen(1);c.sendall(f"229 (|||{p.getsockname()[1]}|)\r\n".encode())
  elif u.startswith("PASV"):p=socket.socket();p.bind(("0.0.0.0",0));p.listen(1);pt=p.getsockname()[1];c.sendall(f"227 (127,0,0,1,{pt>>8},{pt&255})\r\n".encode())
  elif u.startswith("STOR") and p:
   fn=os.path.basename(s.split(" ",1)[1]);c.sendall(b"150 OK\r\n");dc,_=p.accept()
   with open(os.path.join(ROOT,fn),"wb") as f:
    while 1:
     ch=dc.recv(4096)
     if not ch:break
     f.write(ch)
   dc.close();p.close();p=None;c.sendall(b"226 OK\r\n")
  elif u.startswith("QUIT"):c.sendall(b"221 OK\r\n");break
  else:c.sendall(b"200 OK\r\n")
 c.close()
srv=socket.socket();srv.setsockopt(socket.SOL_SOCKET,socket.SO_REUSEADDR,1);srv.bind(("0.0.0.0",21));srv.listen(5)
while 1:threading.Thread(target=h,args=(srv.accept()[0],),daemon=True).start()
