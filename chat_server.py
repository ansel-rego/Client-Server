import socket
host = '0.0.0.0'
port = 12345

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((host, port))

server.listen(1)
print("Server waiting for connection...")

conn, addr = server.accept()
print("Connected to:", addr)

while True:
    message = conn.recv(1024).decode()
    print("Client:", message)

    reply = input("Server: ")
    conn.send(reply.encode())