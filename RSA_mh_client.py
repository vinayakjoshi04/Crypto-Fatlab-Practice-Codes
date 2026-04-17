import socket

# -------------------------
# KEY GENERATION
# -------------------------


# -------------------------
# ENCRYPTION
# -------------------------
def encrypt(M, p, q, e):
    n = p * q
    return pow(M, e, n)

# -------------------------
# MAIN CLIENT
# -------------------------
p, q, e = 3, 11, 3

client = socket.socket()
client.connect(('127.0.0.1', 5001))

# Input messages
M1 = int(input("Enter M1: "))
M2 = int(input("Enter M2: "))

# Encrypt
C1 = encrypt(M1, p, q, e)
C2 = encrypt(M2, p, q, e)

print("C1:", C1)
print("C2:", C2)

cipher = [C1, C2]

# Send to server
encrypted = ','.join(map(str, cipher))
client.send(encrypted.encode())

client.close()