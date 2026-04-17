import socket

def Verify(M, r, s, p, q, g, y):
    H = sum(ord(c) for c in M) % q
    w = pow(s, -1, q)

    u1 = (H * w) % q
    u2 = (r * w) % q

    v = ((pow(g, u1, p) * pow(y, u2, p)) % p) % q

    return v == r

y = pow(g, x, p)