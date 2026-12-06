import base64
import os
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC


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


# Example usage
password = input("password: ")
appKey = input("appKey: ")
appSecret = input("appSecret: ")
refresh_token = input("refreshToken: ")

encrypted_b64_appKey = encrypt_message(password, appKey)
encrypted_b64_appSecret = encrypt_message(password, appSecret)
encrypted_b64_appToken = encrypt_message(password, refresh_token)
print("encrypted_b64_appKey:", encrypted_b64_appKey)
print("encrypted_b64_appSecret:", encrypted_b64_appSecret)
print("encrypted_b64_appToken:", encrypted_b64_appToken)