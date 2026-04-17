import socket

def gcd(a, b):
    if b==0: return a
    return gcd(b, a%b)

def key_generation(p, q, e):
    n = p * q
    phi = (p - 1)*(q - 1)

    if 1 < e < phi and gcd(e, phi) == 1:
        d = pow(e, -1, phi)
        return (d, n)
    else:
        return None
    
def RSA_encryption(msg, p, q, e):
    n = p * q
    cipher = []

    for ch in msg:
        M = ord(ch)
        C = pow(M, e, n)
        cipher.append(C)
    return cipher

def RSA_decryption(cipher, p, q, e):
    d, n = key_generation(p, q, e)
    ans = ""
    for C in cipher:
        M = pow(C, d, n)
        ans += chr(M)
    return ans

p, q, e = 17, 11, 7

server = socket.socket()
server.bind(('127.0.0.1', 1234))
server.listen(1)
conn, addr = server.accept()


# recieve
data = conn.recv(1024).decode()
cipher = list(map(int, data.split(',')))
print("Cipher: ", cipher)

decrypted = RSA_decryption(cipher, p, q, e)
print("Decrypted: ", decrypted)

conn.close()