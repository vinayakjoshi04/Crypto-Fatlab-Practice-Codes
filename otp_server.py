import socket

def otp_decrypt(text, key):
    ans = ""
    for i in range(len(text)):
        C = ord(text[i]) - ord('a')
        K = ord(key[i]) - ord('a')

        M = (C - K) % 26
        ans += chr(M + ord('a'))
    return ans

key = "seqqc"
server = socket.socket()
server.bind(('127.0.0.1', 1234))
server.listen(1)
conn, addr = server.accept()

data = conn.recv(1024).decode()
decrypted = otp_decrypt(data, key)
print("Decrypted message: ", decrypted)

server.close()