from cryptography.fernet import Fernet


class Decryptor:
    def __init__(self, key):
        self.cipher = Fernet(key)

    def decrypt_text(self, encrypted_text):
        decrypted = self.cipher.decrypt(encrypted_text.encode())
        return decrypted.decode()