import socket

server = socket.socket()
host = "localhost"
port = 8081

server.bind((host, port))
server.listen(1)
print("Server waiting on port", port)

conn, addr = server.accept()
print("Connected by", addr)

while True:
    msg = input(">> ")
    conn.send(msg.encode())

    reply = conn.recv(1024).decode()
    print("Client:", reply)