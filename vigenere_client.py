import socket

def vigenere_encrypt(text, key):
    ans = ""
    index = 0
    for ch in text:
        base = ord('a')
        shift = ord(key[index % len(key)]) - ord('a')
        ans += chr((ord(ch) - base + shift) % 26 + base)
        index += 1
    return ans

def vigenere_decrypt(text, key):
    ans = ""
    index = 0
    for ch in text:
        base = ord('a')
        shift = ord(key[index % len(key)]) - ord('a')
        ans += chr((ord(ch) - base - shift) % 26 + base)
    return ans

client = socket.socket()
client.connect(('127.0.0.1', 1234))

data = input()
key = input()
print("Message: ", data)

encrypted = vigenere_encrypt(data, key)
print("encrypted: ", encrypted)
client.send(encrypted.encode())