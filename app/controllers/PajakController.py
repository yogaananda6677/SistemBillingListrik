from PyQt5 import QtWidgets
from PyQt5.QtWidgets import QMainWindow, QMessageBox, QTableWidgetItem, QWidget, QHBoxLayout, QToolButton
from PyQt5.QtCore import Qt, QSize

# --- IMPORT MODEL & VIEW ---
from app.views.Admin.kelola_pajak import Ui_MainWindow 
from app.models.Pajak import Pajak  # Pastikan Model Pajak sudah ada
from app.models.Daya import Daya
from app.views.Admin.form_create_pajak import FormCreatePajak # Asumsi file ini ada
from app.views.Admin.form_update_pajak import FormUpdatePajak # Asumsi file ini ada

class PajakController:
    def __init__(self, dashboardController):
        self.dashboardController = dashboardController

    def start(self):
        # Sembunyikan window dashboard lama
        self.dashboardController.window.hide()

        # Buat window baru
        self.window = QtWidgets.QMainWindow()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self.window)

        # Tampilkan
        self.window.show()

        # Bind tombol
        self.ui.BtnLogout.clicked.connect(self.goBack)
        self.ui.BtnTambah.clicked.connect(self.open_form_create_pajak)

        # Load data ke table saat pertama kali dibuka
        self.load_table_data()

    def goBack(self):
        self.window.close()
        self.dashboardController.window.show()

    def open_form_create_pajak(self):
        self.form_create_pajak = FormCreatePajak()
        
        # 1. Isi data dulu (Load data ke ComboBox)
        self.comboBoxDaya()
        
        # 2. Connect tombol-tombol
        self.form_create_pajak.ui.BtnSubmit.clicked.connect(self.handle_create_pajak)
        self.form_create_pajak.ui.BtnBack.clicked.connect(self.form_create_pajak.close)
        
        # 3. Baru tampilkan window (Show)
        self.form_create_pajak.show()
        self.form_create_pajak.raise_()
        self.form_create_pajak.activateWindow()

    def comboBoxDaya(self):
        """Mengisi ComboBox hanya dengan Daya yang BELUM punya Pajak"""
        try:
            # Panggil fungsi khusus di Model Daya (cek langkah 2 di bawah)
            dataDaya = Daya.get_daya_belum_ada_pajak()
            
            # Sesuaikan 'PIckJenis' dengan nama object ComboBox di UI Form Create kamu
            self.form_create_pajak.ui.PIckJenis.clear()

            # Jika data kosong (semua daya sudah punya pajak)
            if not dataDaya:
                self.form_create_pajak.ui.PIckJenis.addItem("Semua daya sudah ada pajak", None)
                self.form_create_pajak.ui.PIckJenis.setEnabled(False)
                return

            self.form_create_pajak.ui.PIckJenis.setEnabled(True)

            # Looping data
            for row in dataDaya:
                # Tampilan: "900 VA - subsidi"
                label_tampilan = f"{row['daya']} VA - {row['jenis_daya']}"
                id_daya = row['id_daya']

                # Masukkan ke ComboBox (Teks, ID)
                self.form_create_pajak.ui.PIckJenis.addItem(label_tampilan, id_daya)

        except Exception as e:
            print("Error loading combo box daya pajak:", e)

    def handle_create_pajak(self):
        """Handler untuk tombol tambah pajak"""
        try:
            # Ambil Data
            # Sesuaikan nama variabel input di UI kamu (misal: PIckJenis, InPajak/InDaya)
            id_daya = self.form_create_pajak.ui.PIckJenis.currentData()
            jumlah_pajak = self.form_create_pajak.ui.InDaya.text().strip() # Asumsi input text bernama InPajak
            
            # Validasi Input Kosong
            if not id_daya or not jumlah_pajak:
                QMessageBox.warning(self.form_create_pajak, "Peringatan", "Daya dan Jumlah Pajak tidak boleh kosong!")
                return
            
            # Validasi Angka
            try:
                int(jumlah_pajak) 
            except ValueError:
                QMessageBox.warning(self.form_create_pajak, "Peringatan", "Jumlah Pajak harus berupa angka!")
                return
            
            if not self.form_create_pajak.ui.PIckJenis.isEnabled():
                QMessageBox.warning(self.form_create_pajak, "Error", "Tidak ada daya yang tersedia.")
                return

            # Konfirmasi
            reply = QMessageBox.question(
                self.form_create_pajak,
                "Konfirmasi",
                f"Apakah Anda yakin ingin menambahkan pajak?\n\nJumlah: {jumlah_pajak}",
                QMessageBox.Yes | QMessageBox.No
            )
            
            if reply == QMessageBox.Yes:
                try:
                    # Panggil Model Insert
                    Pajak.insert_data(id_daya, jumlah_pajak)
                    
                    QMessageBox.information(self.form_create_pajak, "Sukses", "Data pajak berhasil ditambahkan!")
                    
                    self.form_create_pajak.close()
                    self.load_table_data() # Refresh tabel
                    
                except Exception as insert_error:
                    QMessageBox.critical(self.form_create_pajak, "Error", f"Gagal menambahkan data:\n{str(insert_error)}")
            
        except Exception as e:
            QMessageBox.critical(self.form_create_pajak, "Error", f"Terjadi kesalahan:\n{str(e)}")

    def load_table_data(self):
        """Function untuk memuat data pajak ke dalam table"""
        try:
            pajak_data = Pajak.get_all_data()
            
            if not pajak_data:
                self.ui.tableWidget.setRowCount(0)
                QMessageBox.information(self.window, "Info", "Tidak ada data pajak.")
                return
            
            self.ui.tableWidget.setRowCount(0)
            self.ui.tableWidget.setRowCount(len(pajak_data))
            
            for row, data in enumerate(pajak_data):
                # Kolom 0: ID Pajak
                id_item = QTableWidgetItem(str(data.get('id_pajak', '')))
                id_item.setTextAlignment(Qt.AlignCenter)
                self.ui.tableWidget.setItem(row, 0, id_item)
                
                # Kolom 1: Daya (String gabungan dari query)
                daya_item = QTableWidgetItem(str(data.get('daya', '')))
                daya_item.setTextAlignment(Qt.AlignCenter)
                self.ui.tableWidget.setItem(row, 1, daya_item)
                
                # Kolom 2: Jumlah Pajak
                nominal = str(data.get('pajak', ''))
                # Sesuaikan format tampilan (misal pakai % atau Rp)
                pajak_item = QTableWidgetItem(f"{nominal}") 
                pajak_item.setTextAlignment(Qt.AlignCenter)
                self.ui.tableWidget.setItem(row, 2, pajak_item)
                
                # Kolom 3: Aksi
                self.add_action_buttons(row, str(data.get('id_pajak', '')))
            
            self.ui.tableWidget.resizeColumnsToContents()
            self.window.setWindowTitle(f"Kelola Pajak ({len(pajak_data)} data)")
            
        except Exception as e:
            QMessageBox.critical(self.window, "Error", f"Gagal memuat data:\n{str(e)}")

    def add_action_buttons(self, row, pajak_id):
        """Menambahkan tombol aksi (Edit dan Hapus)"""
        widget = QWidget()
        layout = QHBoxLayout(widget)
        layout.setContentsMargins(5, 5, 5, 5)
        layout.setSpacing(5)
        
        # Tombol Edit
        btn_edit = QToolButton()
        btn_edit.setText("Edit")
        btn_edit.setFixedSize(80, 30)
        btn_edit.setCursor(Qt.PointingHandCursor)
        btn_edit.setStyleSheet("background-color: #3498db; color: white; border-radius: 4px; font-weight: bold;")
        btn_edit.clicked.connect(lambda: self.edit_pajak(pajak_id))
        
        # Tombol Hapus
        btn_delete = QToolButton()
        btn_delete.setText("Hapus")
        btn_delete.setFixedSize(80, 30)
        btn_delete.setCursor(Qt.PointingHandCursor)
        btn_delete.setStyleSheet("background-color: #e74c3c; color: white; border-radius: 4px; font-weight: bold;")
        btn_delete.clicked.connect(lambda: self.delete_pajak(pajak_id))
        
        layout.addWidget(btn_edit)
        layout.addWidget(btn_delete)
        layout.addStretch()
        
        self.ui.tableWidget.setCellWidget(row, 3, widget)
        self.ui.tableWidget.setColumnWidth(3, 180)

    def edit_pajak(self, pajak_id):
        """Handler untuk tombol edit"""
        try:
            # Ambil data spesifik berdasarkan ID
            pajak_data = Pajak.get_by_id(pajak_id)
            
            if pajak_data:
                self.open_form_update_pajak(pajak_id, pajak_data) 
            else:
                QMessageBox.warning(self.window, "Peringatan", "Data tidak ditemukan!")
                
        except Exception as e:
            QMessageBox.critical(self.window, "Error", f"Gagal mengambil data: {str(e)}")

    def open_form_update_pajak(self, pajak_id, data):
        self.form_update = FormUpdatePajak()
        
        # Isi field
        # Sesuaikan 'InDaya' dengan nama input text di Form Update kamu
        self.form_update.ui.InPajak.setText(str(data['pajak']))

        # Bind tombol Update
        self.form_update.ui.BtnSubmit.clicked.connect(lambda: self.handle_update_pajak(pajak_id))

        self.form_update.ui.BtnBack.clicked.connect(self.form_update.close)
        self.form_update.show()

    def handle_update_pajak(self, pajak_id):
        jumlah_pajak = self.form_update.ui.InPajak.text().strip()

        try:
            int(jumlah_pajak)
        except:
            QMessageBox.warning(self.form_update, "Peringatan", "Jumlah Pajak harus angka!")
            return

        reply = QMessageBox.question(
            self.form_update,
            "Konfirmasi",
            f"Yakin update data ini?\n\nJumlah Baru: {jumlah_pajak}",
            QMessageBox.Yes | QMessageBox.No
        )

        if reply == QMessageBox.No:
            return

        try:
            Pajak.update_data(jumlah_pajak, pajak_id)
            QMessageBox.information(self.form_update, "Sukses", "Data pajak berhasil diupdate!")
            self.form_update.close()
            self.load_table_data() 

        except Exception as e:
            QMessageBox.critical(self.form_update, "Error", f"Gagal update data:\n{str(e)}")

    def delete_pajak(self, pajak_id):
        try:
            data = Pajak.get_by_id(pajak_id)
            if not data:
                return
            
            reply = QMessageBox.question(
                self.window,
                "Konfirmasi Hapus",
                f"Yakin hapus pajak ini?\nID: {pajak_id}\nNominal: {data['pajak']}",
                QMessageBox.Yes | QMessageBox.No
            )
            
            if reply == QMessageBox.Yes:
                success = Pajak.delete_data(pajak_id)
                
                if success:
                    QMessageBox.information(self.window, "Sukses", "Data berhasil dihapus!")
                    self.load_table_data()
                else:
                    QMessageBox.critical(self.window, "Error", "Gagal menghapus data.")
                    
        except Exception as e:
            QMessageBox.critical(self.window, "Error", f"Gagal menghapus data: {str(e)}")