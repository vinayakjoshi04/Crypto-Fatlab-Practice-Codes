import socket

def mono_encrypt(text):
    key = "QWERTYUIOPASDFGHJKLZXCVBNM"
    ans = ""
    for ch in text:
        if ch.isupper():
            K = ord(ch) - ord('A')
            ans += key[K]
        else:
            K = ord(ch) - ord('a')
            ans += key[K].lower()
    
    return ans

client = socket.socket()
client.connect(('127.0.0.1', 1234))

data = input()
print("message: ", data)
encrypted = mono_encrypt(data)
print("Encrypted: ", encrypted)
client.send(encrypted.encode())