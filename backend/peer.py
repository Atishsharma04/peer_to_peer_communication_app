import socket
import threading

from encryption import *
from cryptography.hazmat.primitives import serialization


HOST = "0.0.0.0"
PORT = 5000


server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

server.bind((HOST, PORT))
server.listen()


private_key, public_key = generate_keys()

public_key_bytes = public_key.public_bytes(
    encoding=serialization.Encoding.PEM,
    format=serialization.PublicFormat.SubjectPublicKeyInfo
)


connections = []
client_keys = []


def handle_client(conn, addr):

    print("Connected:", addr)

    receiving_file = False
    file = None

    while True:

        data = conn.recv(1024)

        if not data:
            break

        if data.startswith(b"FILE:"):

            filename = data.decode().split(":")[1]

            file = open("received_" + filename, "wb")

            receiving_file = True

            print("Receiving file:", filename)

            continue

        if data == b"EOF":

            receiving_file = False

            file.close()

            print("File received")

            continue

        if receiving_file:

            file.write(data)

        else:

            print("Peer:", data.decode())


def send_messages():

    while True:

        msg = input("You: ")

        for i, conn in enumerate(connections):

            try:

                encrypted = encrypt_message(client_keys[i], msg)

                conn.send(encrypted)

            except:
                pass


def start_server():

    print("Peer server running...")

    threading.Thread(target=send_messages).start()

    while True:

        conn, addr = server.accept()

        client_key_bytes = conn.recv(2048)

        client_public_key = serialization.load_pem_public_key(client_key_bytes)

        conn.send(public_key_bytes)

        connections.append(conn)
        client_keys.append(client_public_key)

        thread = threading.Thread(
            target=handle_client,
            args=(conn, addr, client_public_key)
        )

        thread.start()


start_server()

