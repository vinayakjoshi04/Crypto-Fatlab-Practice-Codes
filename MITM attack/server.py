import socket

p, g, b = 23, 5, 15

server = socket.socket()
server.bind(('127.0.0.1', 1000))
server.listen(1)

print("Server connecting.....")
conn, addr = server.accept()

A = int(conn.recv(1024).decode())

B = pow(g, b, p)
conn.send(str(B).encode())

Ks = pow(A, b, p)

data = conn.recv(1024).decode()
encrypted = list(map(int, data.split(',')))

ans = ""
for C in encrypted:
    ans += chr(C ^ Ks)

print("Decrypted Message: ", ans)