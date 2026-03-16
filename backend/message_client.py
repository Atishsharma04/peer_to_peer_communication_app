import socket

def send_message(ip, port, message):

    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    client.connect((ip, port))

    client.send(message.encode())

    client.close()

    print("Message sent to", ip)