from Crypto.Cipher import DES

key = b"sakher12"
plain_text = b"khatab65"

encrypted = DES.new(key,DES.MODE_ECB).encrypt(plain_text)
print(encrypted)

