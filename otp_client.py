import socket

def otp_encrypt(text, key):
    ans = ""
    for i in range(len(text)):
        M = ord(text[i]) - ord('a')
        K = ord(key[i]) - ord('a')
        C = (M + K) % 26
        ans += chr(C + ord('a'))
    return ans

client = socket.socket()
client.connect(('127.0.0.1', 1234))

key = "seqqc"

msg = input()
encrypted = otp_encrypt(msg, key)
print("Encrypted: ", encrypted)
client.send(encrypted.encode())

client.close()