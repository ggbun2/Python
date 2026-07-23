import socket

ip = "193.168.10.50"
port = 21

s = socket.socket()
s.connect((ip, port))

r = s.recv(1024)
#print(r)

if 'vsFTPD 2.0.5' in str(r):
    print('[ OK ] 찾았당')
else:
    print('[ FAIL ]아쉽당')