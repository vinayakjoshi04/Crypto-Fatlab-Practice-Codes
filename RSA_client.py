import socket
    
def RSA_encryption(msg, p, q, e):
    n = p*q
    cipher = []
    for ch in msg:
        M = ord(ch)
        C = pow(M, e, n)
        cipher.append(C)
    return cipher

client = socket.socket()
client.connect(('127.0.0.1', 1234))

p, q, e = 17, 11, 7

msg = input()
print("Message: ", msg)

encrypted = RSA_encryption(msg, p, q, e)
send_data = ','.join(map(str, encrypted))
client.send(send_data.encode())

print("Encrypted: ", send_data)

client.close()