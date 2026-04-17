import socket

server = socket.socket()
server.bind(('127.0.0.1', 1234))
server.listen(1)

print("Server is wating....")
conn, addr = server.accept()
print("Client connected")

data = conn.recv(4096).decode()
encrypted = list(map(int, data.split(',')))

print("Printing all w0-w15")

for i in range(len(encrypted)):
    print(f"W{i}: {encrypted[i]}")

conn.close()
server.close()