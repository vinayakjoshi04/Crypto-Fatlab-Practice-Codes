import socket

def Sign(M, p, q, g, x, k):
    H = sum(ord(c) for c in M) % q
    r = pow(g, k, p) % q
    k_inv = pow(k, -1, q)

    s = (k_inv * (H + x * r))

    return (r, s)

p, q, g = 23, 11, 2
x = 3
k = 5

client = socket.socket()
client.connect(('127.0.0.1', 5000))

msg = input()

r, s = Sign(msg, p, q, g, x, k)

print("Signature: ",(r, s))

data = f"{msg},{r},{s}"
client.send(data.encode())

client.close()