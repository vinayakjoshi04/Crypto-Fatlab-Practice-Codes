import socket

p, g, b = 23, 5, 15

server = socket.socket()
server.bind(('127.0.0.1', 1234))
server.listen(1)

print("server is connecting...")
conn, addr = server.accept()

A = int(conn.recv(1024).decode())

B = pow(g, b, p)
conn.send(str(B).encode())

K = pow(A, b, p)

data = conn.recv(1024).decode()
encrypted = list(map(int, data.split(',')))
print("Encrypted: ", encrypted)

result = ""
for C in encrypted:
    M = C ^ K
    result += chr(M)

print("Decrypted: ", result)