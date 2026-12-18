import socket
from Crypto.Cipher import AES
import os

port = 5000
# must match the receiver key
key = b"0123456789abcdef0123456789abcdef" 
nonce = os.urandom(12)
dest = "127.0.0.1"
mode = "enc"
message = "username=admin&password=P@ssw0rd123"

if mode == "plain":
    payload = message.encode()
else:
    cipher, tag = AES.new(key, AES.MODE_GCM, nonce=nonce).encrypt_and_digest(message.encode())
    payload = nonce + tag + cipher  
with socket.create_connection((dest, port)) as s:
    s.sendall(payload)

print(f"[sender] sent {len(payload)} bytes in '{mode}' mode")