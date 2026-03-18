import socket
host = '10.201.11.74'
port = 12345

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((host, port))

while True:
    message = input("Client: ")
    client.send(message.encode())

    reply = client.recv(1024).decode()
    print("Server:", reply)