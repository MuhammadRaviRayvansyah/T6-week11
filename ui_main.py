# Nama  : Muhammad Ravi Rayvansyah
# NIM   : F1D02410078
# Kelas : C

from PySide6.QtWidgets import (QMainWindow, QWidget, QHBoxLayout, QVBoxLayout,
                               QTableWidget, QTableWidgetItem, QHeaderView,
                               QToolBar, QLineEdit, QLabel, QTextEdit, QMessageBox, QStatusBar, QDialog)
from PySide6.QtCore import Qt
from PySide6.QtGui import QAction

from api_service import ApiService
from worker import ApiWorker
from dialogs import PostDialog

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Post Manager")
        self.resize(1100, 700)
        self.current_worker = None

        self.setup_ui()
        self.apply_styles()
        self.load_posts()

    def setup_ui(self):
        # Toolbar
        toolbar = QToolBar("Main Toolbar")
        toolbar.setMovable(False)
        self.addToolBar(toolbar)

        self.action_add = QAction("Add Post", self)
        self.action_add.triggered.connect(self.add_post)
        toolbar.addAction(self.action_add)

        self.action_edit = QAction("Edit Post", self)
        self.action_edit.triggered.connect(self.edit_post)
        self.action_edit.setEnabled(False)
        toolbar.addAction(self.action_edit)

        self.action_delete = QAction("Delete Post", self)
        self.action_delete.triggered.connect(self.delete_post)
        self.action_delete.setEnabled(False)
        toolbar.addAction(self.action_delete)

        self.action_refresh = QAction("Refresh", self)
        self.action_refresh.triggered.connect(self.load_posts)
        toolbar.addAction(self.action_refresh)

        toolbar.addSeparator()

        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("Search title...")
        self.search_input.textChanged.connect(self.filter_table)
        self.search_input.setMaximumWidth(250)
        toolbar.addWidget(self.search_input)

        # Central Layout
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QHBoxLayout(central_widget)

        # Kiri: Tabel Data
        self.table = QTableWidget()
        self.table.setColumnCount(4)
        self.table.setHorizontalHeaderLabels(["ID", "Title", "Author", "Status"])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.table.setSelectionBehavior(QTableWidget.SelectRows)
        self.table.setSelectionMode(QTableWidget.SingleSelection)
        self.table.itemSelectionChanged.connect(self.on_row_selected)
        main_layout.addWidget(self.table, stretch=6)

        # Kanan: Detail Data
        detail_layout = QVBoxLayout()
        self.lbl_detail_title = QLabel("Title: -")
        self.lbl_detail_author = QLabel("Author: -")
        self.lbl_detail_slug = QLabel("Slug: -")
        self.lbl_detail_status = QLabel("Status: -")
        
        self.txt_detail_body = QTextEdit()
        self.txt_detail_body.setReadOnly(True)
        
        self.txt_comments = QTextEdit()
        self.txt_comments.setReadOnly(True)

        detail_layout.addWidget(QLabel("<b>POST DETAILS</b>"))
        detail_layout.addWidget(self.lbl_detail_title)
        detail_layout.addWidget(self.lbl_detail_author)
        detail_layout.addWidget(self.lbl_detail_slug)
        detail_layout.addWidget(self.lbl_detail_status)
        detail_layout.addWidget(QLabel("<b>Body:</b>"))
        detail_layout.addWidget(self.txt_detail_body)
        detail_layout.addWidget(QLabel("<b>Comments:</b>"))
        detail_layout.addWidget(self.txt_comments)
        
        detail_widget = QWidget()
        detail_widget.setLayout(detail_layout)
        main_layout.addWidget(detail_widget, stretch=4)

        # Status Bar
        self.status_bar = QStatusBar()
        self.setStatusBar(self.status_bar)
        self.status_bar.showMessage("Ready")

    def apply_styles(self):
        self.setStyleSheet("""
            QMainWindow { background-color: #f8f9fa; }
            QToolBar { background-color: #ffffff; border-bottom: 1px solid #dee2e6; padding: 5px; }
            QTableWidget { background-color: #ffffff; border: 1px solid #dee2e6; selection-background-color: #e9ecef; selection-color: #000000; }
            QHeaderView::section { background-color: #f1f3f5; padding: 6px; border: 1px solid #dee2e6; font-weight: bold; }
            QLabel { color: #343a40; font-size: 13px; margin-top: 4px; }
            QTextEdit { background-color: #ffffff; border: 1px solid #dee2e6; color: #495057; }
            QLineEdit { padding: 6px; border: 1px solid #dee2e6; border-radius: 4px; }
        """)

    def set_loading_state(self, is_loading, message=""):
        self.action_add.setEnabled(not is_loading)
        self.action_refresh.setEnabled(not is_loading)
        self.search_input.setEnabled(not is_loading)
        
        if is_loading:
            self.action_edit.setEnabled(False)
            self.action_delete.setEnabled(False)
            self.status_bar.showMessage(message)
        else:
            has_selection = len(self.table.selectedItems()) > 0
            self.action_edit.setEnabled(has_selection)
            self.action_delete.setEnabled(has_selection)
            self.status_bar.showMessage("Ready")

    def load_posts(self):
        self.set_loading_state(True, "Loading posts...")
        self.current_worker = ApiWorker(ApiService.get_posts)
        self.current_worker.result.connect(self.on_posts_loaded)
        self.current_worker.error.connect(self.on_error)
        self.current_worker.finished.connect(lambda: self.set_loading_state(False))
        self.current_worker.start()

    def on_posts_loaded(self, data):
        posts = data.get("data", [])
        self.table.setRowCount(0)
        for row, post in enumerate(posts):
            self.table.insertRow(row)
            self.table.setItem(row, 0, QTableWidgetItem(str(post.get("id"))))
            self.table.setItem(row, 1, QTableWidgetItem(post.get("title")))
            self.table.setItem(row, 2, QTableWidgetItem(post.get("author")))
            self.table.setItem(row, 3, QTableWidgetItem(post.get("status")))
        self.clear_details()

    def on_row_selected(self):
        selected_items = self.table.selectedItems()
        if not selected_items:
            self.action_edit.setEnabled(False)
            self.action_delete.setEnabled(False)
            self.clear_details()
            return

        self.action_edit.setEnabled(True)
        self.action_delete.setEnabled(True)
        post_id = self.table.item(selected_items[0].row(), 0).text()
        
        self.set_loading_state(True, f"Loading post {post_id} details...")
        self.current_worker = ApiWorker(ApiService.get_post, post_id)
        self.current_worker.result.connect(self.on_post_detail_loaded)
        self.current_worker.error.connect(self.on_error)
        self.current_worker.finished.connect(lambda: self.set_loading_state(False))
        self.current_worker.start()

    def on_post_detail_loaded(self, data):
        post = data.get("data", {})
        self.lbl_detail_title.setText(f"Title: {post.get('title', '')}")
        self.lbl_detail_author.setText(f"Author: {post.get('author', '')}")
        self.lbl_detail_slug.setText(f"Slug: {post.get('slug', '')}")
        self.lbl_detail_status.setText(f"Status: {post.get('status', '')}")
        self.txt_detail_body.setPlainText(post.get('body', ''))
        
        comments = post.get('comments', [])
        comment_texts = []
        for c in comments:
            comment_texts.append(f"Name: {c.get('name')}\\nEmail: {c.get('email')}\\nBody: {c.get('body')}")
        self.txt_comments.setPlainText("\\n---\\n".join(comment_texts))

    def clear_details(self):
        self.lbl_detail_title.setText("Title: -")
        self.lbl_detail_author.setText("Author: -")
        self.lbl_detail_slug.setText("Slug: -")
        self.lbl_detail_status.setText("Status: -")
        self.txt_detail_body.clear()
        self.txt_comments.clear()

    def filter_table(self, text):
        text = text.lower()
        for row in range(self.table.rowCount()):
            item = self.table.item(row, 1)
            self.table.setRowHidden(row, text not in item.text().lower())

    def on_error(self, error_msg):
        QMessageBox.critical(self, "System Error", f"Terjadi kesalahan:\\n{error_msg}")

    def add_post(self):
        dialog = PostDialog(self)
        if dialog.exec() == QDialog.Accepted:
            data = dialog.get_data()
            self.set_loading_state(True, "Creating post...")
            self.current_worker = ApiWorker(ApiService.create_post, data)
            self.current_worker.result.connect(self.on_post_created)
            self.current_worker.error.connect(self.on_error)
            self.current_worker.finished.connect(lambda: self.set_loading_state(False))
            self.current_worker.start()

    def on_post_created(self, response):
        post_id = response.get("data", {}).get("id", "Unknown")
        QMessageBox.information(self, "Success", f"Post berhasil dibuat. ID Server: {post_id}")
        self.load_posts()

    def edit_post(self):
        selected_items = self.table.selectedItems()
        if not selected_items: return
        post_id = self.table.item(selected_items[0].row(), 0).text()
        
        self.set_loading_state(True, "Fetching post for edit...")
        self.current_worker = ApiWorker(ApiService.get_post, post_id)
        self.current_worker.result.connect(lambda data: self.show_edit_dialog(post_id, data))
        self.current_worker.error.connect(self.on_error)
        self.current_worker.finished.connect(lambda: self.set_loading_state(False))
        self.current_worker.start()

    def show_edit_dialog(self, post_id, data):
        post_data = data.get("data", {})
        dialog = PostDialog(self, post_data)
        if dialog.exec() == QDialog.Accepted:
            updated_data = dialog.get_data()
            self.set_loading_state(True, "Updating post...")
            self.current_worker = ApiWorker(ApiService.update_post, post_id, updated_data)
            self.current_worker.result.connect(self.on_post_updated)
            self.current_worker.error.connect(self.on_error)
            self.current_worker.finished.connect(lambda: self.set_loading_state(False))
            self.current_worker.start()

    def on_post_updated(self, response):
        QMessageBox.information(self, "Success", "Post berhasil diperbarui.")
        self.load_posts()

    def delete_post(self):
        selected_items = self.table.selectedItems()
        if not selected_items: return
        post_id = self.table.item(selected_items[0].row(), 0).text()
        
        reply = QMessageBox.question(
            self, "Konfirmasi Hapus", 
            f"Apakah Anda yakin ingin menghapus Post ID {post_id}?\\nPERINGATAN: Semua komentar terkait post ini akan ikut terhapus.",
            QMessageBox.Yes | QMessageBox.No
        )
        
        if reply == QMessageBox.Yes:
            self.set_loading_state(True, f"Deleting post {post_id}...")
            self.current_worker = ApiWorker(ApiService.delete_post, post_id)
            self.current_worker.result.connect(self.on_post_deleted)
            self.current_worker.error.connect(self.on_error)
            self.current_worker.finished.connect(lambda: self.set_loading_state(False))
            self.current_worker.start()

    def on_post_deleted(self, success):
        QMessageBox.information(self, "Success", "Post berhasil dihapus.")
        self.load_posts()