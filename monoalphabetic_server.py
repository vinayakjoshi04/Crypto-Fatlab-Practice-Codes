import socket

def mono_decrypt(text):
    key = "QWERTYUIOPASDFGHJKLZXCVBNM"
    ans = ""

    for ch in text:
        if ch.isalpha():
            if ch.isupper():
                index = key.index(ch)
                ans += chr(index + ord('A'))
            else:
                index = key.index(ch.upper())
                ans += chr(index + ord('a'))
        else:
            ans += ch

    return ans

server = socket.socket()
server.bind(('127.0.0.1', 1234))
server.listen(1)

conn, addr = server.accept()

data = conn.recv(1024).decode()
print("Encrypted: ", data)
decrypted = mono_decrypt(data)
print("Decrypt: ", decrypted)