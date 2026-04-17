import socket

def caesar_encrypt(text, shift):
    result = ""
    for ch in text:
        if ch.isalpha():
            base = 65 if ch.isupper() else 97
            result += chr((ord(ch) - base + shift) % 26 + base)
        else:
            result += ch
    return result

def caesar_decrypt(text, shift):
    return caesar_encrypt(text, -shift)


HOST = '127.0.0.1'
PORT = 65432

client = socket.socket()
client.connect((HOST, PORT))

while True:
    # ---- SEND ----
    msg = input("\nYou: ")
    encrypted = caesar_encrypt(msg, 3)

    print("[Encrypted sent]:", encrypted)
    client.send(encrypted.encode())

    if msg.lower() == "exit":
        break

    # ---- RECEIVE ----
    data = client.recv(1024).decode()
    print("\n[Encrypted received]:", data)

    decrypted = caesar_decrypt(data, 3)
    print("[Decrypted message]:", decrypted)

    if decrypted.lower() == "exit":
        print("Server ended chat.")
        break

client.close()