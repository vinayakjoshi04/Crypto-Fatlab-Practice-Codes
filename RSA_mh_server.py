import socket

# -------------------------
# KEY GENERATION
# -------------------------
def key_generation(p, q, e):
    n = p * q
    phi = (p - 1) * (q - 1)
    d = pow(e, -1, phi)
    return (d, n)


# -------------------------
# DECRYPTION
# -------------------------
def decrypt(C, p, q, e):
    d, n = key_generation(p, q, e)
    return pow(C, d, n)


# -------------------------
# MAIN SERVER
# -------------------------
p, q, e = 3, 11, 3

server = socket.socket()
server.bind(('127.0.0.1', 5001))
server.listen(1)

print("Server waiting...")
conn, addr = server.accept()

# Receive C1, C2
data = conn.recv(1024).decode()
C1, C2 = map(int, data.split(','))

print("Received C1:", C1)
print("Received C2:", C2)

# Homomorphic multiplication
n = p * q
C = (C1 * C2) % n
print("Combined Cipher:", C)

# Decrypt result
result = decrypt(C, p, q, e)
print("Decrypted (M1 * M2):", result)

conn.close()
server.close()