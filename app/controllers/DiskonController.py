from PyQt5 import QtWidgets
from PyQt5.QtWidgets import QMainWindow, QMessageBox, QTableWidgetItem, QWidget, QHBoxLayout, QToolButton
from PyQt5.QtCore import Qt, QSize

# --- IMPORT MODEL & VIEW ---
from app.views.Admin.kelola_diskon import Ui_MainWindow 
from app.models.Diskon import Diskon  # Pastikan Model Diskon sudah ada
from app.models.Daya import Daya
from app.views.Admin.form_create_diskon import FormCreateDiskon # Pastikan file ini ada
from app.views.Admin.form_update_diskon import FormUpdateDiskon # Pastikan file ini ada

class DiskonController:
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
        self.ui.BtnTambah.clicked.connect(self.open_form_create_diskon)

        # Load data ke table saat pertama kali dibuka
        self.load_table_data()

    def goBack(self):
        self.window.close()
        self.dashboardController.window.show()

    def open_form_create_diskon(self):
        self.form_create_diskon = FormCreateDiskon()
        
        # 1. Isi data dulu (Load data ke ComboBox)
        self.comboBoxDaya()
        
        # 2. Connect tombol-tombol
        self.form_create_diskon.ui.BtnSubmit.clicked.connect(self.handle_create_diskon)
        self.form_create_diskon.ui.BtnBack.clicked.connect(self.form_create_diskon.close)
        
        # 3. Baru tampilkan window (Show)
        self.form_create_diskon.show()
        self.form_create_diskon.raise_()
        self.form_create_diskon.activateWindow()

    def comboBoxDaya(self):
        """Mengisi ComboBox hanya dengan Daya yang BELUM punya Diskon"""
        try:
            # Panggil fungsi khusus yang tadi kita buat di Model Daya
            dataDaya = Daya.get_daya_belum_ada_diskon()
            
            self.form_create_diskon.ui.PIckJenis.clear()

            # Jika data kosong (semua daya sudah punya diskon)
            if not dataDaya:
                self.form_create_diskon.ui.PIckJenis.addItem("Semua daya sudah ada diskon", None)
                self.form_create_diskon.ui.PIckJenis.setEnabled(False)
                return

            self.form_create_diskon.ui.PIckJenis.setEnabled(True)

            # Looping data
            for row in dataDaya:
                # Tampilan: "900 VA - subsidi"
                label_tampilan = f"{row['daya']} VA - {row['jenis_daya']}"
                id_daya = row['id_daya']

                # Masukkan ke ComboBox (Teks, ID)
                self.form_create_diskon.ui.PIckJenis.addItem(label_tampilan, id_daya)

        except Exception as e:
            print("Error loading combo box daya diskon:", e)

    def handle_create_diskon(self):
        """Handler untuk tombol tambah diskon"""
        try:
            # Ambil Data            print(id_daya, jumlah_diskon)
            # Pastikan nama input di FormCreateDiskon adalah 'PickDaya' dan 'InDiskon'
            id_daya = self.form_create_diskon.ui.PIckJenis.currentData()
            jumlah_diskon = self.form_create_diskon.ui.InDaya.text().strip()
            
            # Validasi Input Kosong
            if not id_daya or not jumlah_diskon:
                QMessageBox.warning(self.form_create_diskon, "Peringatan", "Daya dan Jumlah Diskon tidak boleh kosong!")
                return
            
            # Validasi Angka
            try:
                int(jumlah_diskon) 
            except ValueError:
                QMessageBox.warning(self.form_create_diskon, "Peringatan", "Jumlah Diskon harus berupa angka!")
                return
            
            # Jika combo box disabled (artinya data habis), jangan lanjut
            if not self.form_create_diskon.ui.PIckJenis.isEnabled():
                QMessageBox.warning(self.form_create_diskon, "Error", "Tidak ada daya yang tersedia untuk ditambahkan.")
                return

            # Konfirmasi
            reply = QMessageBox.question(
                self.form_create_diskon,
                "Konfirmasi",
                f"Apakah Anda yakin ingin menambahkan diskon?\n\nJumlah: Rp {jumlah_diskon}",
                QMessageBox.Yes | QMessageBox.No
            )
            
            if reply == QMessageBox.Yes:
                try:
                    # Panggil Model Insert
                    Diskon.insert_data(id_daya, jumlah_diskon)
                    
                    QMessageBox.information(self.form_create_diskon, "Sukses", "Data diskon berhasil ditambahkan!")
                    
                    self.form_create_diskon.close()
                    self.load_table_data() # Refresh tabel
                    
                except Exception as insert_error:
                    QMessageBox.critical(self.form_create_diskon, "Error", f"Gagal menambahkan data:\n{str(insert_error)}")
            
        except Exception as e:
            QMessageBox.critical(self.form_create_diskon, "Error", f"Terjadi kesalahan:\n{str(e)}")

    def load_table_data(self):
        """Function untuk memuat data diskon ke dalam table"""
        try:
            # Panggil query select_all / get_all_data dari model Diskon
            diskon_data = Diskon.get_all_data()
            
            if not diskon_data:
                self.ui.tableWidget.setRowCount(0)
                QMessageBox.information(self.window, "Info", "Tidak ada data diskon.")
                return
            
            self.ui.tableWidget.setRowCount(0)
            self.ui.tableWidget.setRowCount(len(diskon_data))
            
            for row, data in enumerate(diskon_data):
                # Kolom 0: ID Diskon
                id_item = QTableWidgetItem(str(data.get('id_diskon', '')))
                id_item.setTextAlignment(Qt.AlignCenter)
                self.ui.tableWidget.setItem(row, 0, id_item)
                
                # Kolom 1: Daya (String gabungan dari query)
                daya_item = QTableWidgetItem(str(data.get('daya', '')))
                daya_item.setTextAlignment(Qt.AlignCenter)
                self.ui.tableWidget.setItem(row, 1, daya_item)
                
                # Kolom 2: Jumlah Diskon
                nominal = str(data.get('diskon', ''))
                diskon_item = QTableWidgetItem(f"{nominal} %") 
                diskon_item.setTextAlignment(Qt.AlignCenter)
                self.ui.tableWidget.setItem(row, 2, diskon_item)
                
                # Kolom 3: Aksi
                self.add_action_buttons(row, str(data.get('id_diskon', '')))
            
            self.ui.tableWidget.resizeColumnsToContents()
            self.window.setWindowTitle(f"Kelola Diskon ({len(diskon_data)} data)")
            
        except Exception as e:
            QMessageBox.critical(self.window, "Error", f"Gagal memuat data:\n{str(e)}")

    def add_action_buttons(self, row, diskon_id):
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
        btn_edit.clicked.connect(lambda: self.edit_diskon(diskon_id))
        
        # Tombol Hapus
        btn_delete = QToolButton()
        btn_delete.setText("Hapus")
        btn_delete.setFixedSize(80, 30)
        btn_delete.setCursor(Qt.PointingHandCursor)
        btn_delete.setStyleSheet("background-color: #e74c3c; color: white; border-radius: 4px; font-weight: bold;")
        btn_delete.clicked.connect(lambda: self.delete_diskon(diskon_id))
        
        layout.addWidget(btn_edit)
        layout.addWidget(btn_delete)
        layout.addStretch()
        
        self.ui.tableWidget.setCellWidget(row, 3, widget)
        self.ui.tableWidget.setColumnWidth(3, 180)

    def edit_diskon(self, diskon_id):
        """Handler untuk tombol edit"""
        try:
            # Ambil data spesifik berdasarkan ID
            diskon_data = Diskon.get_by_id(diskon_id)
            
            if diskon_data:
                # diskon_data[0] karena fetchall balikin list
                self.open_form_update_diskon(diskon_id, diskon_data) 
            else:
                QMessageBox.warning(self.window, "Peringatan", "Data tidak ditemukan!")
                
        except Exception as e:
            QMessageBox.critical(self.window, "Error", f"Gagal mengambil data: {str(e)}")

    def open_form_update_diskon(self, diskon_id, data):
        self.form_update = FormUpdateDiskon()
        
        # Isi field (Biasanya daya tidak diedit, hanya nominal diskonnya)
        # Asumsi nama input di form update adalah InDiskon
        self.form_update.ui.InDaya.setText(str(data['diskon']))

        # Bind tombol Update
        self.form_update.ui.BtnSubmit.clicked.connect(lambda: self.handle_update_diskon(diskon_id))

        self.form_update.ui.BtnBack.clicked.connect(self.form_update.close)
        self.form_update.show()

    def handle_update_diskon(self, diskon_id):
        jumlah_diskon = self.form_update.ui.InDaya.text().strip()

        try:
            int(jumlah_diskon)
        except:
            QMessageBox.warning(self.form_update, "Peringatan", "Jumlah Diskon harus angka!")
            return

        reply = QMessageBox.question(
            self.form_update,
            "Konfirmasi",
            f"Yakin update data ini?\n\nJumlah Baru: {jumlah_diskon}",
            QMessageBox.Yes | QMessageBox.No
        )

        if reply == QMessageBox.No:
            return

        try:
            # Update data (Hanya update nominal, ID daya biasanya tetap)
            Diskon.update_data(jumlah_diskon, diskon_id)

            QMessageBox.information(self.form_update, "Sukses", "Data diskon berhasil diupdate!")

            self.form_update.close()
            self.load_table_data() 

        except Exception as e:
            QMessageBox.critical(self.form_update, "Error", f"Gagal update data:\n{str(e)}")

    def delete_diskon(self, diskon_id):
        try:
            # Ambil data dulu buat konfirmasi (opsional, biar pesannya jelas)
            data_list = Diskon.get_by_id(diskon_id)
            if not data_list:
                return

            data = data_list # Asumsi get_by_id sudah dictionary
            
            reply = QMessageBox.question(
                self.window,
                "Konfirmasi Hapus",
                f"Yakin hapus diskon ini?\nID: {diskon_id}\nNominal: {data['diskon']}",
                QMessageBox.Yes | QMessageBox.No
            )
            
            if reply == QMessageBox.Yes:
                success = Diskon.delete_data(diskon_id)
                
                if success:
                    QMessageBox.information(self.window, "Sukses", "Data berhasil dihapus!")
                    self.load_table_data()
                else:
                    QMessageBox.critical(self.window, "Error", "Gagal menghapus data.")
                    
        except Exception as e:
            QMessageBox.critical(self.window, "Error", f"Gagal menghapus data: {str(e)}")