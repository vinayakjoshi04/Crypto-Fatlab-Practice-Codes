import socket

p, g = 23, 5

xs = 4
yc = 3

server_conn = socket.socket()
server_conn.connect(('127.0.0.1', 1000))


attacker = socket.socket()
attacker.bind(('127.0.0.1', 2000))
attacker.listen(1)

print("Attacker waiting for client...")
client_conn, addr = attacker.accept()

A = int(client_conn.recv(1024).decode())

Bs = pow(g, xs, p)
server_conn.send(str(Bs).encode())

B = int(server_conn.recv(1024).decode())

Bc = pow(g, yc, p)
client_conn.send(str(Bc).encode())

Kc = pow(A, yc, p)
Ks = pow(B, xs, p)

data = client_conn.recv(1024).decode()
encrypted = list(map(int, data.split(',')))
print("Encrypted: ", encrypted)

result = ""
for C in encrypted:
    result += chr(C ^ Kc)

print("Message: ", result)

cipher = []
for ch in result:
    cipher.append(ord(ch) ^ Ks)

send_msg = ','.join(map(str, cipher))
server_conn.send(send_msg.encode())