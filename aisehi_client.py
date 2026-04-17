import socket

def caeser_encrypt(text, shift):
    ans = ""
    for ch in text:
        if ch.isalpha():
            base = ord('a') if ch.islower() else ord('A')
            ans += chr((ord(ch) - base + shift) % 26 + base)
    return ans


client = socket.socket()
client.connect(('127.0.0.1', 1234))

data = input()
print("Message: ", data)
encrypted = caeser_encrypt(data, 3)
print("Encrypted: ", encrypted)
client.send(encrypted.encode())