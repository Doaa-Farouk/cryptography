from Crypto.Cipher import AES
import os


key = b"02536e8aa2ff0e62d89ddff4f8c31235"
folder = "/drive/Cryptography/code/cryptography/2026_labs/files/"

for f in os.listdir(folder):
    path = os.path.join(folder, f)
    
    with open(path, "rb") as file:
        content = file.read()
        nonce = content[:12]
        tag = content[12:28]
        data = content[28:]
        decrypted = AES.new(key, AES.MODE_GCM, nonce=nonce).decrypt_and_verify(data, tag)

    with open(path, "wb") as file:
        file.write(decrypted)