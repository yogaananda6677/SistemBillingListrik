from PyQt5.QtWidgets import (
    QApplication, QWidget, QLabel, QLineEdit, QComboBox,
    QPushButton, QVBoxLayout, QHBoxLayout
)
import sys

class RegisterForm(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Form Register")

        # =========================
        # Input Umum
        # =========================
        self.label_username = QLabel("Username")
        self.input_username = QLineEdit()

        self.label_password = QLabel("Password")
        self.input_password = QLineEdit()
        self.input_password.setEchoMode(QLineEdit.Password)

        self.label_role = QLabel("Role")
        self.select_role = QComboBox()
        self.select_role.addItems(["-- Pilih Role --", "admin", "pelanggan"])

        # =========================
        # Input Khusus Admin
        # =========================
        self.label_kode_admin = QLabel("Kode Admin")
        self.input_kode_admin = QLineEdit()

        # =========================
        # Input Khusus Pelanggan
        # =========================
        self.label_id_daya = QLabel("ID Daya Pelanggan")
        self.input_id_daya = QLineEdit()

        self.label_diskon = QLabel("Diskon Pelanggan")
        self.input_diskon = QLineEdit()

        # =========================
        # Tombol Submit
        # =========================
        self.btn_register = QPushButton("Register")
        self.btn_register.clicked.connect(self.on_register)

        # =========================
        # Layout
        # =========================
        layout = QVBoxLayout()

        layout.addWidget(self.label_username)
        layout.addWidget(self.input_username)

        layout.addWidget(self.label_password)
        layout.addWidget(self.input_password)

        layout.addWidget(self.label_role)
        layout.addWidget(self.select_role)

        # Group Admin
        self.admin_widgets = QWidget()
        admin_layout = QVBoxLayout()
        admin_layout.addWidget(self.label_kode_admin)
        admin_layout.addWidget(self.input_kode_admin)
        self.admin_widgets.setLayout(admin_layout)
        layout.addWidget(self.admin_widgets)

        # Group Pelanggan
        self.pelanggan_widgets = QWidget()
        pelanggan_layout = QVBoxLayout()
        pelanggan_layout.addWidget(self.label_id_daya)
        pelanggan_layout.addWidget(self.input_id_daya)
        pelanggan_layout.addWidget(self.label_diskon)
        pelanggan_layout.addWidget(self.input_diskon)
        self.pelanggan_widgets.setLayout(pelanggan_layout)
        layout.addWidget(self.pelanggan_widgets)

        layout.addWidget(self.btn_register)

        self.setLayout(layout)

        # Awal: sembunyikan dua grup
        self.admin_widgets.hide()
        self.pelanggan_widgets.hide()

        # Event on change role
        self.select_role.currentIndexChanged.connect(self.role_changed)

    # =============================
    # Function ketika role berubah
    # =============================
    def role_changed(self):
        role = self.select_role.currentText()

        if role == "admin":
            self.admin_widgets.show()
            self.pelanggan_widgets.hide()

        elif role == "pelanggan":
            self.admin_widgets.hide()
            self.pelanggan_widgets.show()

        else:
            self.admin_widgets.hide()
            self.pelanggan_widgets.hide()

    # =============================
    # Submit
    # =============================
    def on_register(self):
        username = self.input_username.text()
        password = self.input_password.text()
        role = self.select_role.currentText()

        if role == "admin":
            print("Reg Admin:")
            print("Kode Admin:", self.input_kode_admin.text())

        elif role == "pelanggan":
            print("Reg Pelanggan:")
            print("ID daya:", self.input_id_daya.text())
            print("Diskon:", self.input_diskon.text())

        print("Username:", username)
        print("Password:", password)
        print("Role:", role)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = RegisterForm()
    window.show()
    sys.exit(app.exec_())
