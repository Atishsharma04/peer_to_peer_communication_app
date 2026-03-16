from zeroconf import Zeroconf, ServiceBrowser

import socket
import threading
import os

from encryption import *
from cryptography.hazmat.primitives import serialization


PORT = 5000


# ---------------- PEER DISCOVERY ----------------

class PeerListener:

    def __init__(self):
        self.peers = []

    def add_service(self, zeroconf, service_type, name):

        info = zeroconf.get_service_info(service_type, name)

        if info:

            ip = ".".join(map(str, info.addresses[0]))

            self.peers.append((name, ip, info.port))


def discover_peers():

    zeroconf = Zeroconf()

    listener = PeerListener()

    browser = ServiceBrowser(
        zeroconf,
        "_p2pchat._tcp.local.",
        listener
    )

    print("Scanning for peers on LAN...")

    input("Press ENTER to show peers...\n")

    zeroconf.close()

    return listener.peers


# ---------------- SELECT PEER ----------------

peers = discover_peers()

if not peers:
    print("No peers found.")
    exit()

print("\nAvailable peers:\n")

for i, peer in enumerate(peers):
    print(i, ":", peer[0], "(", peer[1], ")")

choice = int(input("\nSelect peer number: "))

HOST = peers[choice][1]
PORT = peers[choice][2]


# ---------------- SOCKET SETUP ----------------

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

client.connect((HOST, PORT))


# ---------------- RSA KEYS ----------------

private_key, public_key = generate_keys()

public_key_bytes = public_key.public_bytes(
    encoding=serialization.Encoding.PEM,
    format=serialization.PublicFormat.SubjectPublicKeyInfo
)


# Send our public key
client.send(public_key_bytes)


# Receive server public key
server_key_bytes = client.recv(2048)

server_public_key = serialization.load_pem_public_key(server_key_bytes)


# ---------------- FILE SENDING ----------------

def send_file(filepath):

    try:

        with open(filepath, "rb") as file:

            filename = os.path.basename(filepath)

            client.send(f"FILE:{filename}".encode())

            data = file.read(1024)

            while data:

                client.send(data)

                data = file.read(1024)

            client.send(b"EOF")

        print("File sent successfully.")

    except Exception as e:

        print("File send error:", e)


# ---------------- RECEIVE ----------------

def receive():

    while True:

        try:

            data = client.recv(1024)

            if not data:
                break

            try:

                msg = decrypt_message(private_key, data)

                print("Peer:", msg)

            except:

                print("Received non-text data")

        except:
            break


# ---------------- SEND ----------------

def send():

    while True:

        msg = input("You: ")

        if msg.startswith("/file"):

            parts = msg.split(" ")

            if len(parts) < 2:
                print("Usage: /file <path>")
                continue

            path = parts[1]

            send_file(path)

        else:

            encrypted_msg = encrypt_message(server_public_key, msg)

            client.send(encrypted_msg)


# ---------------- THREADS ----------------

threading.Thread(target=receive).start()
threading.Thread(target=send).start()