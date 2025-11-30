import sys
from PyQt5.QtWidgets import (
    QApplication, QWidget, QTableWidget, QTableWidgetItem,
    QPushButton, QHBoxLayout, QVBoxLayout, QMessageBox
)
from PyQt5.QtCore import Qt


class CRUDTable(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("PyQt5 - CRUD Table dengan Tombol Edit & Delete")
        self.resize(600, 300)

        # TATABELsetWindowTitleBELsetWindowTitle
        self.table = QTableWidget()
        self.table.setColumnCount(4)  # 2 data + 2 tombol
        self.table.setHorizontalHeaderLabels(["Username", "Email", "Edit", "Hapus"])
        self.table.setColumnWidth(0, 150)
        self.table.setColumnWidth(1, 180)
        self.table.setColumnWidth(2, 80)
        self.table.setColumnWidth(3, 80)

        # Data contoh
        self.data = [
            {"username": "yoga", "email": "yoga@gmail.com"},
            {"username": "budi", "email": "budi@example.com"},
            {"username": "sari", "email": "sari@example.com"},
        ]

        self.load_table()

        layout = QVBoxLayout()
        layout.addWidget(self.table)
        self.setLayout(layout)

    def load_table(self):
        self.table.setRowCount(len(self.data))

        for row, item in enumerate(self.data):
            self.table.setItem(row, 0, QTableWidgetItem(item["username"]))
            self.table.setItem(row, 1, QTableWidgetItem(item["email"]))

            # Tombol Edit
            btn_edit = QPushButton("Edit")
            btn_edit.clicked.connect(lambda ch, r=row: self.edit_row(r))
            self.table.setCellWidget(row, 2, btn_edit)

            # Tombol Hapus
            btn_delete = QPushButton("Hapus")
            btn_delete.clicked.connect(lambda ch, r=row: self.delete_row(r))
            self.table.setCellWidget(row, 3, btn_delete)

    def edit_row(self, row):
        username = self.data[row]["username"]
        email = self.data[row]["email"]
        QMessageBox.information(self, "Edit", f"Edit data:\nUsername: {username}\nEmail: {email}")

        # Di sini tinggal munculkan form edit
        # atau update database

    def delete_row(self, row):
        username = self.data[row]["username"]

        confirm = QMessageBox.question(
            self, "Konfirmasi",
            f"Yakin hapus '{username}'?",
            QMessageBox.Yes | QMessageBox.No
        )

        if confirm == QMessageBox.Yes:
            self.data.pop(row)
            self.load_table()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    win = CRUDTable()
    win.show()
    sys.exit(app.exec_())
