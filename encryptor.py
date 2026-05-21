from cryptography.fernet import Fernet


def generate_key():
    return Fernet.generate_key()


class Encryptor:
    def __init__(self, key):
        self.cipher = Fernet(key)

    def encrypt_text(self, text):
        encrypted = self.cipher.encrypt(text.encode())
        return encrypted.decode()