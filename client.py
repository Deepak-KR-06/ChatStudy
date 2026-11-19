import socket

client = socket.socket()
host = "localhost"
port = 8081

client.connect((host, port))
print("Connected to server")

while True:
    msg = client.recv(1024).decode()
    print("Server:", msg)

    reply = input(">> ")
    client.send(reply.encode())