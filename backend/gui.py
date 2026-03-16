import socket
import threading
import tkinter as tk

from encryption import *
from cryptography.hazmat.primitives import serialization


root = tk.Tk()
root.title("Open Peer Chat")
root.geometry("400x500")

chat_box = tk.Text(root)
chat_box.pack(pady=10)

msg_entry = tk.Entry(root, width=30)
msg_entry.pack(side=tk.LEFT, padx=10)


HOST = "127.0.0.1"
PORT = 5000

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

private_key, public_key = generate_keys()

public_key_bytes = public_key.public_bytes(
    encoding=serialization.Encoding.PEM,
    format=serialization.PublicFormat.SubjectPublicKeyInfo
)

client.connect((HOST, PORT))

client.send(public_key_bytes)

server_key_bytes = client.recv(2048)

server_public_key = serialization.load_pem_public_key(server_key_bytes)


def receive():

    while True:

        try:

            data = client.recv(1024)

            msg = decrypt_message(private_key, data)

            chat_box.insert(tk.END, "Peer: " + msg + "\n")

        except:
            break


def send_message():

    msg = msg_entry.get()

    encrypted = encrypt_message(server_public_key, msg)

    client.send(encrypted)

    chat_box.insert(tk.END, "You: " + msg + "\n")

    msg_entry.delete(0, tk.END)


send_button = tk.Button(root, text="Send", command=send_message)
send_button.pack(side=tk.LEFT)

threading.Thread(target=receive).start()

root.mainloop()