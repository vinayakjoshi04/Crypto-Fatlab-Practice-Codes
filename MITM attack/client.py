import socket

p, g, a, = 23, 5, 6

client = socket.socket()
client.connect(('127.0.0.1', 2000))

A = pow(g, a, p)
client.send(str(A).encode())

B = int(client.recv(1024).decode())

Kc = pow(B, a, p)

msg = input()
print("Message: ", msg)

cipher = []
for ch in msg:
    M = ord(ch)
    C = M ^ Kc
    cipher.append(C)

encrypted = ','.join(map(str, cipher))
print("Encrypted: ", encrypted)

client.send(encrypted.encode())

client.close()