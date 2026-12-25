import base64
import os
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
import json

def encrypt_message(password: str, plaintext: str) -> str:
  # 1. Generate a random 16-byte salt and 12-byte IV (nonce)
  salt = os.urandom(16)
  iv = os.urandom(12)

  # 2. Derive a 32-byte (256-bit) key using PBKDF2-SHA256
  kdf = PBKDF2HMAC(
      algorithm=hashes.SHA256(),
      length=32,
      salt=salt,
      iterations=600_000,
  )
  key = kdf.derive(password.encode("utf-8"))

  # 3. Encrypt with AES-GCM (automatically appends the 16-byte auth tag)
  aesgcm = AESGCM(key)
  ciphertext_with_tag = aesgcm.encrypt(iv, plaintext.encode("utf-8"), None)

  # 4. Pack [salt (16B) + iv (12B) + ciphertext_with_tag] into Base64
  payload = salt + iv + ciphertext_with_tag
  return base64.b64encode(payload).decode("utf-8")


f = open("decrypted_dropbox_token.json", "r")
decrypted_json = json.loads(f.read())
f.close()

# Example usage
password = input("password: ")
appKey = decrypted_json["appKey"] #input("appKey: ")
appSecret = decrypted_json["appSecret"] #input("appSecret: ")
refresh_token = decrypted_json["refresh_token"] #input("refreshToken: ")
#apiKey = decrypted_json["apiKey"]
print(appKey)
print(appSecret)
print(refresh_token)
#print(apiKey)
proceed = input("proeed to encrypt")
encrypted_b64_appKey = encrypt_message(password, appKey)
encrypted_b64_appSecret = encrypt_message(password, appSecret)
encrypted_b64_appToken = encrypt_message(password, refresh_token)
#encrypted_b64_apiKey = encrypt_message(password, apiKey)

print("encrypted_b64_appKey:", encrypted_b64_appKey)
print("encrypted_b64_appSecret:", encrypted_b64_appSecret)
print("encrypted_b64_appToken:", encrypted_b64_appToken)
#print("encrypted_b64_apiKey:", encrypted_b64_apiKey)


f = open("dropbox_token.json", "r")
encrypted_json = json.loads(f.read())
f.close()
print(encrypted_json)
encrypted_json["appKey"] = encrypted_b64_appKey
encrypted_json["appSecret"] = encrypted_b64_appSecret
encrypted_json["refresh_token"] = encrypted_b64_appToken
#encrypted_json["apiKey"] = encrypted_b64_apiKey

with open("dropbox_token.json", "w") as outfile:
    json.dump(encrypted_json, outfile, indent=4)