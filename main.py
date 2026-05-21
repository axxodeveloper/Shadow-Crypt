import sys
from PyQt6.QtWidgets import QApplication
from PyQt6.QtGui import QIcon
from ui import ShadowCryptUI

if __name__ == "__main__":
    app = QApplication(sys.argv)
    
    window = ShadowCryptUI()
    window.setWindowIcon (QIcon("logo.png"))
    window.show()
    
    sys.exit(app.exec())