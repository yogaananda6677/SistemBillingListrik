from PyQt5 import QtWidgets
from PyQt5.QtWidgets import QMainWindow, QMessageBox, QTableWidgetItem, QWidget, QHBoxLayout, QToolButton
from PyQt5.QtCore import Qt, QSize

# Import UI dan Model yang sesuai
# Pastikan nama file UI import-nya benar sesuai struktur folder kamu
from app.views.Admin.kelola_tarif import Ui_MainWindow 
from app.models.Tarif_listrik import TarifListrik as Tarif
from app.views.Admin.form_create_tarif import FormCreateTarif # Asumsi ada form create tarif
from app.views.Admin.form_update_tarif import FormUpdateTarif # Asumsi ada form update tarif
from app.models.Daya import Daya
from app.services.Tarif_listrik_services import TarifListrikServices

class TarifController:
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

        # Bind tombol (Sesuaikan nama tombol di UI kelola_tarif kamu)
        self.ui.BtnLogout.clicked.connect(self.goBack)
        self.ui.BtnTambah.clicked.connect(self.open_form_create_tarif)

        # Load data ke table saat pertama kali dibuka
        self.load_table_data()

    def goBack(self):
        self.window.close()
        self.dashboardController.window.show()

    def open_form_create_tarif(self):
            self.form_create_tarif = FormCreateTarif()
            
            # 1. Isi data dulu (Load data)
            self.comboBoxDaya()
            
            # 2. Connect tombol-tombol
            self.form_create_tarif.ui.BtnSubmit.clicked.connect(self.handle_create_tarif)
            # Tombol back sudah benar seperti ini
            self.form_create_tarif.ui.BtnBack.clicked.connect(self.form_create_tarif.close)
            
            # 3. Baru tampilkan window (Show)
            self.form_create_tarif.show()
            self.form_create_tarif.raise_()
            self.form_create_tarif.activateWindow()

    def comboBoxDaya(self):
            try:
                # 1. Ambil data dari model
                dataDaya = Daya.get_daya_belum_ada_tarif()
                
                # 2. Bersihkan dulu combobox agar tidak dobel jika fungsi dipanggil ulang
                self.form_create_tarif.ui.PickDaya.clear()

                # 3. Looping untuk memasukkan SEMUA data
                for row in dataDaya:
                    # Siapkan teks yang akan dilihat user (Contoh: "900 - subsidi")
                    # Gunakan str() untuk jaga-jaga jika 'daya' masih integer
                    label_tampilan = f"{row['daya']} VA - {row['jenis_daya']}"
                    
                    # Ambil ID yang akan disembunyikan
                    id_daya = row['id_daya']

                    # 4. Masukkan ke ComboBox
                    # Parameter 1: Teks yang muncul di layar
                    # Parameter 2: Data tersembunyi (ID) yang kita butuhkan untuk coding
                    self.form_create_tarif.ui.PickDaya.addItem(label_tampilan, id_daya)

            except Exception as e:
                print("Error loading combo box daya:", e)

    def handle_create_tarif(self):
        """Handler untuk tombol tambah tarif"""
        try:
            # AMBIL DATA DARI FORM (Sesuaikan nama object input di Qt Designer kamu)
            # Misal: inDaya untuk input daya, inTarif untuk input harga per kwh
            daya = self.form_create_tarif.ui.PickDaya.currentData()
            tarif_perkwh = self.form_create_tarif.ui.InHarga.text().strip()
            
            # VALIDASI INPUT
            if not daya or not tarif_perkwh:
                QMessageBox.warning(self.form_create_tarif, "Peringatan", "Daya dan Tarif tidak boleh kosong!")
                return
            
            # Validasi angka (karena tarif per kwh pasti angka)
            try:
                int(daya)
                int(tarif_perkwh) # Pastikan tarif juga angka
            except ValueError:
                QMessageBox.warning(self.form_create_tarif, "Peringatan", "Daya dan Tarif harus berupa angka!")
                return
            # Validasi tarif
            valid = TarifListrikServices.check_daya_exists(daya)
            if valid:
                QMessageBox.warning(self.form_create_tarif, "Peringatan" , "Data Daya sudah ada tidak bisa ditambahkan")
                return
            
            # Konfirmasi
            reply = QMessageBox.question(
                self.form_create_tarif,
                "Konfirmasi",
                f"Apakah Anda yakin ingin menambahkan tarif?\n\nDaya: {daya}\nTarif/kWh: {tarif_perkwh}",
                QMessageBox.Yes | QMessageBox.No
            )
            
            if reply == QMessageBox.Yes:
                # PROSES INSERT DATA
                try:
                    # Asumsi method di model: insert_data(daya, tarif_perkwh)
                    Tarif.insert_data(daya, tarif_perkwh)
                    
                    # MESSAGE SUKSES
                    QMessageBox.information(
                        self.form_create_tarif,
                        "Sukses",
                        f"Data tarif berhasil ditambahkan!"
                    )
                    
                    self.form_create_tarif.close()
                    self.load_table_data() # Refresh tabel
                    
                except Exception as insert_error:
                    QMessageBox.critical(
                        self.form_create_tarif,
                        "Error",
                        f"Gagal menambahkan data tarif:\n{str(insert_error)}"
                    )
            
        except Exception as e:
            QMessageBox.critical(
                self.form_create_tarif,
                "Error",
                f"Terjadi kesalahan:\n{str(e)}"
            )

    def load_table_data(self):
        """Function untuk memuat data tarif ke dalam table"""
        try:
            tarif_data = Tarif.select_all()
            if not tarif_data:
                self.ui.tableWidget.setRowCount(0)
                QMessageBox.information(self.window, "Info", "Tidak ada data tarif.")
                return
            
            self.ui.tableWidget.setRowCount(0)
            self.ui.tableWidget.setRowCount(len(tarif_data))
            
            for row, data in enumerate(tarif_data):
                # DATA DICTIONARY - Akses dengan key dari database
                
                # Kolom 0: ID Tarif
                id_item = QTableWidgetItem(str(data.get('id_tarif', '')))
                id_item.setTextAlignment(Qt.AlignCenter)
                self.ui.tableWidget.setItem(row, 0, id_item)
                
                # Kolom 1: Daya
                daya_item = QTableWidgetItem(str(data.get('daya', '')))
                daya_item.setTextAlignment(Qt.AlignCenter)
                self.ui.tableWidget.setItem(row, 1, daya_item)
                
                # Kolom 2: Tarif per kWh
                # Kita format jadi string biasa, atau format currency "Rp. xxx"
                nominal = str(data.get('hargaPerKwh', ''))
                tarif_item = QTableWidgetItem(f"Rp {nominal}") 
                tarif_item.setTextAlignment(Qt.AlignCenter)
                self.ui.tableWidget.setItem(row, 2, tarif_item)
                
                # Kolom 3: Aksi
                self.add_action_buttons(row, str(data.get('id_tarif', '')))
            
            self.ui.tableWidget.resizeColumnsToContents()
            self.window.setWindowTitle(f"Kelola Tarif ({len(tarif_data)} data)")
            
        except Exception as e:
            QMessageBox.critical(
                self.window,
                "Error",
                f"Gagal memuat data:\n{str(e)}"
            )

    def add_action_buttons(self, row, tarif_id):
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
        btn_edit.setStyleSheet("""
            QToolButton {
                background-color: #3498db;
                color: white;
                border: none;
                border-radius: 4px;
                font-weight: bold;
            }
            QToolButton:hover {
                background-color: #2980b9;
            }
        """)
        btn_edit.clicked.connect(lambda: self.edit_tarif(tarif_id))
        
        # Tombol Hapus
        btn_delete = QToolButton()
        btn_delete.setText("Hapus")
        btn_delete.setFixedSize(80, 30)
        btn_delete.setCursor(Qt.PointingHandCursor)
        btn_delete.setStyleSheet("""
            QToolButton {
                background-color: #e74c3c;
                color: white;
                border: none;
                border-radius: 4px;
                font-weight: bold;
            }
            QToolButton:hover {
                background-color: #c0392b;
            }
        """)
        btn_delete.clicked.connect(lambda: self.delete_tarif(tarif_id))
        
        layout.addWidget(btn_edit)
        layout.addWidget(btn_delete)
        layout.addStretch()
        
        self.ui.tableWidget.setCellWidget(row, 3, widget) # Kolom ke-3 (index 3) adalah kolom Aksi
        self.ui.tableWidget.setColumnWidth(3, 180)

    def edit_tarif(self, tarif_id):
        """Handler untuk tombol edit"""
        try:
            tarif_data = Tarif.get_by_id(tarif_id)
            
            if tarif_data:
                # tarif_data[0] karena biasanya fetchall mengembalikan list of dicts
                self.open_form_update_tarif(tarif_id, tarif_data)
            else:
                QMessageBox.warning(self.window, "Peringatan", "Data tidak ditemukan!")
                
        except Exception as e:
            QMessageBox.critical(self.window, "Error", f"Gagal mengambil data: {str(e)}")

    def open_form_update_tarif(self, tarif_id, data):
        self.form_update = FormUpdateTarif()
        
        # Isi field sesuai data yang ada di database
        # Asumsi nama field di UI FormUpdateTarif adalah InDaya dan InTarif
        # self.form_update.ui.PickDaya.setCurrentText(str(data['daya']))
        self.form_update.ui.InHarga.setText(str(data['hargaPerKwh']))

        # Bind tombol Update
        self.form_update.ui.BtnSubmit.clicked.connect(lambda: self.handle_update_tarif(tarif_id))

        # Tombol Back
        self.form_update.ui.BtnBack.clicked.connect(self.form_update.close)

        self.form_update.show()

    def handle_update_tarif(self, tarif_id):
        # daya = self.form_update.ui.InDaya.text().strip()
        tarif_perkwh = self.form_update.ui.InHarga.text().strip()

        # Validasi
        # if not daya or not tarif_perkwh:
        #     QMessageBox.warning(self.form_update, "Peringatan", "Semua field harus diisi!")
        #     return
        
        try:
            # int(daya)
            int(tarif_perkwh)
        except:
            QMessageBox.warning(self.form_update, "Peringatan", "Daya dan Tarif harus angka!")
            return

        reply = QMessageBox.question(
            self.form_update,
            "Konfirmasi",
            f"Yakin update data ini?\n\nTarif/kWh: {tarif_perkwh}",
            QMessageBox.Yes | QMessageBox.No
        )

        if reply == QMessageBox.No:
            return

        # Update ke database
        try:
            # Memanggil fungsi update_tarif yang kita buat di awal tadi
            # Urutan param: update_tarif(daya, tarif_perkwh, id_tarif)
            Tarif.update_data( tarif_perkwh, tarif_id)

            QMessageBox.information(self.form_update, "Sukses", "Data tarif berhasil diupdate!")

            self.form_update.close()
            self.load_table_data()  # Refresh table

        except Exception as e:
            QMessageBox.critical(self.form_update, "Error", f"Gagal update data:\n{str(e)}")

    def delete_tarif(self, tarif_id):
        """Handler untuk tombol hapus"""
        try:
            tarif_data = Tarif.get_by_id(tarif_id)

            # print(tarif_data , "tarif_data")
            
            if not tarif_data:
                QMessageBox.warning(self.window, "Peringatan", "Data tidak ditemukan!")
                return
            
            data = tarif_data
            
            reply = QMessageBox.question(
                self.window,
                "Konfirmasi Hapus",
                f"Apakah Anda yakin ingin menghapus data ini?\n\n"
                f"ID: {data['id_tarif']}\n"
                f"Daya: {data['daya']}\n"
                f"Tarif/kWh: {data['hargaPerKwh']}",
                QMessageBox.Yes | QMessageBox.No
            )
            
            if reply == QMessageBox.Yes:
                success = Tarif.delete_data(tarif_id)
                
                if success:
                    QMessageBox.information(self.window, "Sukses", "Data berhasil dihapus!")
                    self.load_table_data()
                else:
                    QMessageBox.critical(self.window, "Error", "Gagal menghapus data.")
                    
        except Exception as e:
            QMessageBox.critical(self.window, "Error", f"Gagal menghapus data: {str(e)}")