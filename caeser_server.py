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

server = socket.socket()
server.bind((HOST, PORT))
server.listen(1)

print("Server waiting...")
conn, addr = server.accept()
print("Connected by:", addr)

while True:
    # ---- RECEIVE ----
    data = conn.recv(1024).decode()
    print("\n[Encrypted received]:", data)

    decrypted = caesar_decrypt(data, 3)
    print("[Decrypted message]:", decrypted)

    if decrypted.lower() == "exit":
        print("Client ended chat.")
        break

    # ---- SEND ----
    msg = input("\nYou: ")
    encrypted = caesar_encrypt(msg, 3)

    print("[Encrypted sent]:", encrypted)
    conn.send(encrypted.encode())

    if msg.lower() == "exit":
        break

conn.close()