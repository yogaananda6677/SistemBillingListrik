from PyQt5 import QtWidgets, QtGui, QtCore
from PyQt5.QtWidgets import QMainWindow, QTableWidgetItem, QMessageBox, QWidget, QHBoxLayout, QPushButton, QDialog, QFormLayout, QLineEdit, QLabel
from app.views.Admin.kelola_admin import Ui_KelolaAdmin
from app.services.Admin_services import AdminServices

# --- FORM DIALOG SEDERHANA (Untuk Tambah/Edit) ---
class FormAdminDialog(QDialog):
    def __init__(self, parent=None, data=None):
        super().__init__(parent)
        self.setWindowTitle("Form Admin")
        self.setFixedSize(400, 350)
        self.data = data
        
        layout = QFormLayout()
        
        self.inpNama = QLineEdit()
        self.inpUsername = QLineEdit()
        self.inpEmail = QLineEdit()
        self.inpJabatan = QLineEdit()
        self.inpPassword = QLineEdit()
        self.inpPassword.setEchoMode(QLineEdit.Password)
        
        layout.addRow("Nama Lengkap:", self.inpNama)
        layout.addRow("Username:", self.inpUsername)
        layout.addRow("Email:", self.inpEmail)
        layout.addRow("Jabatan:", self.inpJabatan)
        layout.addRow("Password:", self.inpPassword)
        
        # Tombol Simpan
        self.btnSimpan = QPushButton("Simpan")
        self.btnSimpan.setStyleSheet("background-color: #27ae60; color: white; padding: 8px; font-weight: bold;")
        self.btnSimpan.clicked.connect(self.accept)
        layout.addRow(self.btnSimpan)
        
        self.setLayout(layout)
        
        # Jika Mode Edit (data ada), isi form
        if data:
            self.inpNama.setText(data.get('nama'))
            self.inpUsername.setText(data.get('username'))
            self.inpEmail.setText(data.get('email'))
            self.inpJabatan.setText(data.get('jabatan'))
            self.inpUsername.setReadOnly(True) # Username tidak boleh diganti saat edit
            self.inpPassword.setPlaceholderText("Isi jika ingin mengganti password")


# --- CONTROLLER UTAMA ---
class KelolaAdminController:
    def __init__(self, dashboardController):
        self.dashboardController = dashboardController
        
    def start(self):
        self.dashboardController.window.hide()
        self.window = QMainWindow()
        self.ui = Ui_KelolaAdmin()
        self.ui.setupUi(self.window)
        self.window.show()
        
        # Event Listeners
        self.ui.BtnBack.clicked.connect(self.goBack)
        self.ui.BtnTambah.clicked.connect(self.open_tambah_admin)
        self.ui.BtnSearch.clicked.connect(self.handle_search)
        
        # Load Data Awal
        self.load_data()

    def goBack(self):
        self.window.close()
        self.dashboardController.window.show()

    def load_data(self, data_list=None):
        """Memuat data ke tabel. Jika data_list kosong, ambil semua."""
        try:
            if data_list is None:
                admins = AdminServices.get_all_admins()
            else:
                admins = data_list
            
            self.ui.tableWidget.setRowCount(len(admins))
            
            for row, data in enumerate(admins):
                self.ui.tableWidget.setItem(row, 0, QTableWidgetItem(str(data['id_users'])))
                self.ui.tableWidget.setItem(row, 1, QTableWidgetItem(data['nama']))
                self.ui.tableWidget.setItem(row, 2, QTableWidgetItem(data['username']))
                self.ui.tableWidget.setItem(row, 3, QTableWidgetItem(data['email']))
                self.ui.tableWidget.setItem(row, 4, QTableWidgetItem(data['jabatan']))
                
                # Tombol Aksi
                self.add_action_buttons(row, data)
                
        except Exception as e:
            print("Error loading table:", e)

    def add_action_buttons(self, row, data_admin):
        widget = QWidget()
        layout = QHBoxLayout(widget)
        layout.setContentsMargins(5, 2, 5, 2)
        
        # Edit
        btn_edit = QPushButton("Edit")
        btn_edit.setStyleSheet("background-color: #f39c12; color: white;")
        btn_edit.clicked.connect(lambda: self.open_edit_admin(data_admin))
        
        # Hapus
        btn_del = QPushButton("Hapus")
        btn_del.setStyleSheet("background-color: #c0392b; color: white;")
        btn_del.clicked.connect(lambda: self.handle_delete(data_admin['username']))
        
        layout.addWidget(btn_edit)
        layout.addWidget(btn_del)
        self.ui.tableWidget.setCellWidget(row, 5, widget)

    def handle_search(self):
        keyword = self.ui.search_input.text()
        if keyword:
            results = AdminServices.search_admins(keyword)
            self.load_data(results)
        else:
            self.load_data() # Reset ke semua data

    # --- LOGIKA TAMBAH ---
    def open_tambah_admin(self):
        dialog = FormAdminDialog(self.window)
        if dialog.exec_() == QDialog.Accepted:
            # Ambil input
            nama = dialog.inpNama.text()
            username = dialog.inpUsername.text()
            email = dialog.inpEmail.text()
            jabatan = dialog.inpJabatan.text()
            password = dialog.inpPassword.text()
            
            # Validasi sederhana
            if not username or not password or not nama:
                QMessageBox.warning(self.window, "Gagal", "Username, Password, dan Nama wajib diisi!")
                return

            # Panggil Service Create
            try:
                # Role default 'admin'
                AdminServices.create_admin(username, password, nama, email, 'admin', jabatan)
                QMessageBox.information(self.window, "Sukses", "Admin berhasil ditambahkan!")
                self.load_data()
            except Exception as e:
                QMessageBox.critical(self.window, "Error", f"Gagal menambah admin: {e}")

    # --- LOGIKA EDIT ---
    def open_edit_admin(self, data_admin):
        dialog = FormAdminDialog(self.window, data=data_admin)
        if dialog.exec_() == QDialog.Accepted:
            nama = dialog.inpNama.text()
            email = dialog.inpEmail.text()
            jabatan = dialog.inpJabatan.text()
            password = dialog.inpPassword.text()
            username = data_admin['username'] # Username asli (kunci)

            # Jika password kosong, jangan diupdate (kirim password lama atau handle di service)
            # Karena service kamu mengharuskan password, kita harus kirim.
            # Idealnya service dicek: jika password kosong, skip update password.
            # Disini kita asumsikan wajib isi atau pakai logika sederhana:
            if not password:
                QMessageBox.warning(self.window, "Info", "Password harus diisi untuk konfirmasi update.")
                return

            try:
                AdminServices.update_admin(username, password, nama, email, jabatan)
                QMessageBox.information(self.window, "Sukses", "Data admin berhasil diperbarui!")
                self.load_data()
            except Exception as e:
                QMessageBox.critical(self.window, "Error", f"Gagal update admin: {e}")

    # --- LOGIKA HAPUS ---
    def handle_delete(self, username):
        reply = QMessageBox.question(
            self.window, "Konfirmasi Hapus", 
            f"Yakin ingin menghapus admin '{username}'?",
            QMessageBox.Yes | QMessageBox.No
        )
        
        if reply == QMessageBox.Yes:
            try:
                AdminServices.delete_admin(username)
                QMessageBox.information(self.window, "Sukses", "Admin berhasil dihapus.")
                self.load_data()
            except Exception as e:
                QMessageBox.critical(self.window, "Error", f"Gagal menghapus: {e}")