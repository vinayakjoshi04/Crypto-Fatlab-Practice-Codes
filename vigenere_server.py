import socket

def vigenere_encrypt(text, key):
    result = ""
    key = key.lower()
    key_index = 0

    for ch in text:
        if ch.isalpha():
            shift = ord(key[key_index % len(key)]) - 97
            base = 65 if ch.isupper() else 97
            result += chr((ord(ch) - base + shift) % 26 + base)
            key_index += 1
        else:
            result += ch
    return result


def vigenere_decrypt(text, key):
    result = ""
    key = key.lower()
    key_index = 0

    for ch in text:
        if ch.isalpha():
            shift = ord(key[key_index % len(key)]) - 97
            base = 65 if ch.isupper() else 97
            result += chr((ord(ch) - base - shift) % 26 + base)
            key_index += 1
        else:
            result += ch
    return result


HOST = '127.0.0.1'
PORT = 1234

server = socket.socket()
server.bind((HOST, PORT))
server.listen(1)

conn, addr = server.accept()


# ---- RECEIVE ----
data = conn.recv(1024).decode()
print("\n[Encrypted received]:", data)

key = input()
decrypted = vigenere_decrypt(data, key)
print("[Decrypted message]:", decrypted)

conn.close()