from encryption import *

private_key, public_key = generate_keys()

message = "Hello Peer"

encrypted = encrypt_message(public_key, message)

print("Encrypted:", encrypted)

decrypted = decrypt_message(private_key, encrypted)

print("Decrypted:", decrypted)