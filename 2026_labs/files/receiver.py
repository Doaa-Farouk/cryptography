import socket
from Crypto.Cipher import AES

host = "0.0.0.0"
port = 5000
key = b"0123456789abcdef0123456789abcdef"  

mode = "enc"

with socket.socket() as s:
    s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    s.bind((host, port))
    s.listen()
    print(f"[receiver] listening on {port} in '{mode}' mode")
    
    
    
    while True:
        conn, addr = s.accept()
        with conn:
            data = conn.recv(4096)
            print(f"[receiver] got {len(data)} bytes from {addr[0]}")
            if mode == "plain":
                print("[receiver] message:", data.decode())
            else:
                nonce, tag, ciphertext = data[:12], data[12:28], data[28:]
                cipher = AES.new(key, AES.MODE_GCM, nonce=nonce)
                message = cipher.decrypt_and_verify(ciphertext, tag)
                print("[receiver] decrypted message:", message.decode())
