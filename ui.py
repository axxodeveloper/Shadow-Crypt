import os
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QVBoxLayout, QWidget, QTextEdit, QLineEdit, QPushButton, QHBoxLayout, QFileDialog, QLabel
)
from encryptor import Encryptor
from decryptor import Decryptor
from styles import STYLE

class ShadowCryptUI(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Shadow Crypt By AXXO")
        self.setGeometry(100, 100, 800, 600)
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout()

        self.input_text = QTextEdit()
        self.input_text.setPlaceholderText("Enter text to encrypt or paste encrypted text here...")
        layout.addWidget(self.input_text)

        self.key_input = QLineEdit()
        self.key_input.setPlaceholderText("Enter encryption key (or generate one)...")
        layout.addWidget(self.key_input)

        self.output_text = QTextEdit()
        self.output_text.setReadOnly(True)
        layout.addWidget(self.output_text)

        button_layout = QHBoxLayout()

        encrypt_btn = QPushButton("Encrypt")
        generate_key_btn = QPushButton("Generate Key")
        decrypt_btn = QPushButton("Decrypt")
        import_btn = QPushButton("Import .AXXO")
        decrypt_file_btn = QPushButton("Decrypt File")
        save_btn = QPushButton("Save .AXXO")

        encrypt_btn.clicked.connect(self.encrypt_text)
        generate_key_btn.clicked.connect(self.generate_new_key)
        decrypt_btn.clicked.connect(self.decrypt_text)
        import_btn.clicked.connect(self.import_axxo_file)
        decrypt_file_btn.clicked.connect(self.decrypt_from_file)
        save_btn.clicked.connect(self.save_output)

        button_layout.addWidget(encrypt_btn)
        button_layout.addWidget(generate_key_btn)
        button_layout.addWidget(decrypt_btn)
        button_layout.addWidget(import_btn)
        button_layout.addWidget(decrypt_file_btn)
        button_layout.addWidget(save_btn)

        layout.addLayout(button_layout)

        container = QWidget()
        container.setLayout(layout)
        self.setCentralWidget(container)
        self.setStyleSheet(STYLE)

    def encrypt_text(self):
        text = self.input_text.toPlainText().strip()

        if not text:
            self.show_error("Please enter text to encrypt.")
            return

        try:
            key = self.key_input.text().strip().encode()

            if not key:
                self.show_error("Please enter a key first or generate one.")
                return

            encryptor = Encryptor(key)
            encrypted = encryptor.encrypt_text(text)

            self.output_text.setText(encrypted)

        except Exception as e:
            self.show_error(f"Encryption Failed:\n{str(e)}")

    def decrypt_text(self):
        text = self.input_text.toPlainText().strip()

        if not text:
            self.show_error("Please enter encrypted text to decrypt.")
            return

        try:
            key = self.key_input.text().strip().encode()

            if not key:
                self.show_error("Please enter a key first.")
                return

            decryptor = Decryptor(key)
            decrypted = decryptor.decrypt_text(text)

            self.output_text.setText(decrypted)

        except Exception as e:
            self.show_error(
                "Decryption Failed.\n\n"
                "Possible reasons:\n"
                "- Wrong key\n"
                "- Invalid encrypted text\n"
                "- Modified encrypted data\n\n"
                f"Error:\n{str(e)}"
            )

    def import_axxo_file(self):
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Open AXXO File",
            "vault/",
            "AXXO Files (*.axxo)"
        )

        if file_path:
            try:
                with open(file_path, "r", encoding="utf-8") as file:
                    data = file.read()

                if "AXXO::SHADOWCRYPT" not in data:
                    self.show_error("Invalid AXXO file.")
                    return

                key = data.split("KEY:")[1].split("DATA:")[0].strip()
                encrypted_text = data.split("DATA:")[1].split("END")[0].strip()

                self.key_input.setText(key)
                self.input_text.setText(encrypted_text)

                self.output_text.setText("File loaded successfully. Click Decrypt 🔓")

            except Exception as e:
                self.show_error(f"Failed to load file:\n{str(e)}")

    def decrypt_from_file(self):
        try:
            text = self.input_text.toPlainText().strip()
            key = self.key_input.text().strip().encode()

            if not text:
                self.show_error("No encrypted text found.")
                return

            decryptor = Decryptor(key)
            decrypted = decryptor.decrypt_text(text)

            self.output_text.setText(decrypted)

        except Exception as e:
            self.show_error(f"Decryption Failed:\n{str(e)}")

    def save_output(self):
        content = self.output_text.toPlainText()

        if not content:
            self.show_error("No output to save.")
            return

        os.makedirs("vault", exist_ok=True)

        file_path, _ = QFileDialog.getSaveFileName(
            self,
            "Save AXXO File",
            "vault/encrypted.axxo",
            "AXXO Files (*.axxo)",
        )

        if file_path:
            key = self.key_input.text()

            save_data = f"""AXXO::SHADOWCRYPT
KEY:
{key}
DATA:
{content}
END"""

            with open(file_path, "w", encoding="utf-8") as file:
                file.write(save_data)
    
    def generate_new_key(self):
        from cryptography.fernet import Fernet
        new_key = Fernet.generate_key().decode()
        self.key_input.setText(new_key)
    
    def show_error(self, message):
        error_dialog = QLabel(message)
        error_dialog.setStyleSheet("color: red;")
        self.output_text.setText(error_dialog.text())


if __name__ == "__main__":
    app = QApplication([])
    window = ShadowCryptUI()
    window.show()
    app.exec()