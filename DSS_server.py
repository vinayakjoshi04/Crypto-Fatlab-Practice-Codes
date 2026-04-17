import socket

def Verify(M, r, s, p, q, g, y):
    H = sum(ord(c) for c in M) % q
    w = pow(s, -1, q)

    u1 = (H * w) % q
    u2 = (r * w) % q

    v = ((pow(g, u1, p) * pow(y, u2, p)) % p) % q

    return v == r

p, q, g = 23, 11, 2
x = 3
y = pow(g, x, p)

server = socket.socket()
server.bind(('127.0.0.1', 5000))
server.listen(1)
conn, addr = server.accept()

data = conn.recv(1024).decode()
msg, r, s = data.split(',')

r = int(r)
s = int(s)

if Verify(msg, r, s, p, q, g, y):
    print("Signature VALID ✅")
else:
    print("Signature INVALID ❌")

conn.close()