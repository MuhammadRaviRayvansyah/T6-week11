# Nama  : Muhammad Ravi Rayvansyah
# NIM   : F1D02410078
# Kelas : C

from PySide6.QtWidgets import (QDialog, QFormLayout, QLineEdit, QTextEdit, 
                               QComboBox, QDialogButtonBox, QVBoxLayout, QMessageBox)

class PostDialog(QDialog):
    def __init__(self, parent=None, post_data=None):
        super().__init__(parent)
        self.setWindowTitle("Add Post" if not post_data else "Edit Post")
        self.resize(500, 400)

        self.title_input = QLineEdit()
        self.author_input = QLineEdit()
        self.slug_input = QLineEdit()
        self.status_input = QComboBox()
        self.status_input.addItems(["published", "draft"])
        self.body_input = QTextEdit()

        if post_data:
            self.title_input.setText(post_data.get("title", ""))
            self.author_input.setText(post_data.get("author", ""))
            self.slug_input.setText(post_data.get("slug", ""))
            self.status_input.setCurrentText(post_data.get("status", "draft"))
            self.body_input.setPlainText(post_data.get("body", ""))

        layout = QFormLayout()
        layout.addRow("Title:", self.title_input)
        layout.addRow("Author:", self.author_input)
        layout.addRow("Slug:", self.slug_input)
        layout.addRow("Status:", self.status_input)
        layout.addRow("Body:", self.body_input)

        self.button_box = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        self.button_box.accepted.connect(self.validate_and_accept)
        self.button_box.rejected.connect(self.reject)

        main_layout = QVBoxLayout()
        main_layout.addLayout(layout)
        main_layout.addWidget(self.button_box)
        self.setLayout(main_layout)

    def validate_and_accept(self):
        if not self.title_input.text().strip() or not self.author_input.text().strip() or \
           not self.slug_input.text().strip() or not self.body_input.toPlainText().strip():
            QMessageBox.warning(self, "Validation Error", "Semua field wajib diisi!")
            return
        self.accept()

    def get_data(self):
        return {
            "title": self.title_input.text().strip(),
            "body": self.body_input.toPlainText().strip(),
            "author": self.author_input.text().strip(),
            "slug": self.slug_input.text().strip(),
            "status": self.status_input.currentText()
        }