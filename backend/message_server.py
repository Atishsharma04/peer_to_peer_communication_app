import socket

HOST = "0.0.0.0"
PORT = 9000

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server.bind((HOST, PORT))
server.listen()

print("Message server running on port", PORT)

while True:

    conn, addr = server.accept()

    data = conn.recv(1024)

    if data:

        message = data.decode()

        print("Message received from", addr[0], ":", message)

    conn.close()