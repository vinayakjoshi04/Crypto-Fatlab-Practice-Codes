import socket

def to_binary(msg):
    ans = ""
    for ch in msg:
        ans += format(ord(ch), '08b')
    return ans

def padding(bin_msg):
    x = len(bin_msg)

    padded = bin_msg + '1'

    K = (896 - (x + 1)) % 1024
    padded += '0' * K

    length_bin = format(x, '0128b')
    padded += length_bin

    return padded

def create_words(padded):
    words = []

    for i in range(0, 1024, 64):
        word = padded[i:i+64]
        words.append(word)
    return words


client = socket.socket()
client.connect(('127.0.0.1', 1234))
print("Client connected")


msg = input()
bin_msg = to_binary(msg)

padded = padding(bin_msg)

words = create_words(padded)

encrypted = ','.join(map(str, words))
print("Encrypted: ", encrypted)
client.send(encrypted.encode())

client.close()