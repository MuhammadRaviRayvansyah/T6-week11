# Nama  : Muhammad Ravi Rayvansyah
# NIM   : F1D02410078
# Kelas : C

import sys
from PySide6.QtWidgets import QApplication
from ui_main import MainWindow

if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    window = MainWindow()
    window.show()
    sys.exit(app.exec())