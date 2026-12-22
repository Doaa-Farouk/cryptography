from Crypto.Cipher import AES
import os 


key = b"02536e8aa2ff0e62d89ddff4f8c31235"

folder = "/drive/Cryptography/code/cryptography/2026_labs/files/"
nonce = os.urandom(12)

for f in os.listdir(folder):
    path = os.path.join(folder, f)
    
    with open(path, "rb") as file:
        content = file.read()

        encrypted, tag = AES.new(key, AES.MODE_GCM, nonce=nonce).encrypt_and_digest(content)
    with open(path, "wb") as file:
        file.write(nonce + tag + encrypted)


