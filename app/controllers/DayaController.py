from PyQt5 import QtWidgets
from PyQt5.QtWidgets import QMainWindow, QMessageBox, QTableWidgetItem, QWidget, QHBoxLayout, QPushButton, QToolButton
from PyQt5.QtCore import Qt
from app.views.Admin.kelola_daya import Ui_MainWindow
from app.models.Daya import Daya
from app.views.Admin.form_create_daya import FormCreateDaya
from PyQt5.QtCore import QSize
from app.views.Admin.form_update_daya import FormUpdateDaya

class DayaController:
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
        self.ui.BtnTambah.clicked.connect(self.open_form_create_daya)

        # Load data ke table saat pertama kali dibuka
        self.load_table_data()
        
        # # Connect tombol search jika ada
        # if hasattr(self.ui, 'BtnSearch'):
        #     self.ui.BtnSearch.clicked.connect(self.search_data)
        
        # # Connect search input jika ada
        # if hasattr(self.ui, 'search_input'):
        #     self.ui.search_input.returnPressed.connect(self.search_data)


    def goBack(self):
        self.window.close()
        self.dashboardController.window.show()

    def open_form_create_daya(self):
        self.form_create_daya = FormCreateDaya()
        self.comboBoxJenisDaya()
        self.form_create_daya.ui.BtnSubmit.clicked.connect(self.handle_create_daya)  # Tambahkan ini
        self.form_create_daya.ui.BtnBack.clicked.connect(self.form_create_daya.close)
        self.form_create_daya.show()
        self.form_create_daya.raise_()
        self.form_create_daya.activateWindow()

    def comboBoxJenisDaya(self):
        self.form_create_daya.ui.PickRole_2.addItems(["subsidi", "non-subsidi"])

    def handle_create_daya(self):
        """Handler untuk tombol tambah daya"""
        try:
            # AMBIL DATA DARI FORM
            daya = self.form_create_daya.ui.inDaya.text().strip()
            jenis_daya = self.form_create_daya.ui.PickRole_2.currentText()
            
            # VALIDASI INPUT
            if not daya:
                QMessageBox.warning(self.form_create_daya, "Peringatan", "Daya tidak boleh kosong!")
                return
            
            if not jenis_daya:
                QMessageBox.warning(self.form_create_daya, "Peringatan", "Jenis daya harus dipilih!")
                return
            
            # Validasi angka
            try:
                int(daya)
            except ValueError:
                QMessageBox.warning(self.form_create_daya, "Peringatan", "Daya harus berupa angka!")
                return
            
            # Konfirmasi
            reply = QMessageBox.question(
                self.form_create_daya,
                "Konfirmasi",
                f"Apakah Anda yakin ingin menambahkan daya?\n\nDaya: {daya}\nJenis: {jenis_daya}",
                QMessageBox.Yes | QMessageBox.No
            )
            
            if reply == QMessageBox.Yes:
                # PROSES INSERT DATA
                try:
                    Daya.insert_data(daya, jenis_daya)
                    
                    # MESSAGE SUKSES
                    QMessageBox.information(
                        self.form_create_daya,
                        "Sukses",
                        f"Data daya berhasil ditambahkan!\n\nDaya: {daya}\nJenis: {jenis_daya}"
                    )
                    
                    # Tutup form
                    self.form_create_daya.close()
                    
                    # Tambahkan refresh data jika perlu
                    # self.refresh_table_data()
                    
                except Exception as insert_error:
                    # MESSAGE GAGAL
                    QMessageBox.critical(
                        self.form_create_daya,
                        "Error",
                        f"Gagal menambahkan data daya:\n{str(insert_error)}"
                    )
            
        except Exception as e:
            QMessageBox.critical(
                self.form_create_daya,
                "Error",
                f"Terjadi kesalahan:\n{str(e)}"
            )


    def load_table_data(self):
        """Function untuk memuat data daya ke dalam table"""
        try:
            # Ambil semua data dari model Daya
            daya_data = Daya.get_all_data()
            
            if not daya_data:
                self.ui.tableWidget.setRowCount(0)
                QMessageBox.information(self.window, "Info", "Tidak ada data daya.")
                return
            
            # Clear table terlebih dahulu
            self.ui.tableWidget.setRowCount(0)
            
            # Set jumlah baris sesuai data
            self.ui.tableWidget.setRowCount(len(daya_data))
            
            # Isi data ke table
            for row, data in enumerate(daya_data):
                # DATA DICTIONARY - Akses dengan key
                # ID Daya (kolom 0)
                id_item = QTableWidgetItem(str(data.get('id_daya', '')))
                id_item.setTextAlignment(Qt.AlignCenter)
                self.ui.tableWidget.setItem(row, 0, id_item)
                
                # Daya (kolom 1)
                daya_item = QTableWidgetItem(str(data.get('daya', '')))
                daya_item.setTextAlignment(Qt.AlignCenter)
                self.ui.tableWidget.setItem(row, 1, daya_item)
                
                # Jenis Daya (kolom 2)
                jenis_item = QTableWidgetItem(str(data.get('jenis_daya', '')))
                jenis_item.setTextAlignment(Qt.AlignCenter)
                self.ui.tableWidget.setItem(row, 2, jenis_item)
                
                # Kolom Aksi (kolom 3) - Tambah tombol Edit dan Hapus
                self.add_action_buttons(row, str(data.get('id_daya', '')))
            
            # Auto resize columns
            self.ui.tableWidget.resizeColumnsToContents()
            
            # Tampilkan jumlah data
            self.window.setWindowTitle(f"Kelola Daya ({len(daya_data)} data)")
            
        except Exception as e:
            QMessageBox.critical(
                self.window,
                "Error",
                f"Gagal memuat data:\n{str(e)}"
            )
    from PyQt5.QtWidgets import QToolButton


    def add_action_buttons(self, row, daya_id):
        """Menambahkan tombol aksi (Edit dan Hapus) pada kolom terakhir"""
        widget = QWidget()
        layout = QHBoxLayout(widget)
        layout.setContentsMargins(5, 5, 5, 5)
        layout.setSpacing(5)
        
        # Tombol Edit dengan QToolButton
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
        btn_edit.clicked.connect(lambda: self.edit_daya(daya_id))
        
        # Tombol Hapus dengan QToolButton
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
        btn_delete.clicked.connect(lambda: self.delete_daya(daya_id))
        
        layout.addWidget(btn_edit)
        layout.addWidget(btn_delete)
        layout.addStretch()
        
        self.ui.tableWidget.setCellWidget(row, 3, widget)
        self.ui.tableWidget.setColumnWidth(3, 180)

    def edit_daya(self, daya_id):
        """Handler untuk tombol edit"""
        try:
            # Ambil data berdasarkan ID
            daya_data = Daya.get_by_id(daya_id)
            print(daya_id)
            print(daya_data)

            
            if daya_data:
                self.open_form_update_daya(daya_id, daya_data[0])
            else:
                QMessageBox.warning(self.window, "Peringatan", "Data tidak ditemukan!")
                
        except Exception as e:
            QMessageBox.critical(self.window, "Error", f"Gagal mengambil data: {str(e)}")


    def open_form_update_daya(self, daya_id, data):
        self.form_update = FormUpdateDaya()
        
        # Isi field sesuai data
        self.form_update.ui.InDaya.setText(str(data['daya']))
        self.form_update.ui.PIckJenis.addItems(["subsidi", "non-subsidi"])
        self.form_update.ui.PIckJenis.setCurrentText(data['jenis_daya'])

        # Bind tombol Update → panggil handler update
        self.form_update.ui.BtnSubmit.clicked.connect(lambda: self.handle_update_daya(daya_id))

        # Tombol Back
        self.form_update.ui.BtnBack.clicked.connect(self.form_update.close)

        self.form_update.show()

    def handle_update_daya(self, daya_id):
        daya = self.form_update.ui.InDaya.text().strip()
        jenis = self.form_update.ui.PIckJenis.currentText().strip()

        # Validasi
        if not daya:
            QMessageBox.warning(self.form_update, "Peringatan", "Daya tidak boleh kosong!")
            return

        try:
            int(daya)
        except:
            QMessageBox.warning(self.form_update, "Peringatan", "Daya harus berupa angka!")
            return

        reply = QMessageBox.question(
            self.form_update,
            "Konfirmasi",
            f"Yakin update data ini?\n\nDaya: {daya}\nJenis: {jenis}",
            QMessageBox.Yes | QMessageBox.No
        )

        if reply == QMessageBox.No:
            return

        # Update ke database
        try:
            Daya.update_data(daya, jenis, daya_id)

            QMessageBox.information(self.form_update, "Sukses", "Data daya berhasil diupdate!")

            self.form_update.close()
            self.load_table_data()  # Refresh table

        except Exception as e:
            QMessageBox.critical(self.form_update, "Error", f"Gagal update data:\n{str(e)}")



    def delete_daya(self, daya_id):
        """Handler untuk tombol hapus"""
        try:
            # Ambil data untuk konfirmasi
            daya_data = Daya.get_by_id(daya_id)
            print(daya_id)
            
            if not daya_data:
                QMessageBox.warning(self.window, "Peringatan", "Data tidak ditemukan!")
                return
            
            # Konfirmasi penghapusan
            reply = QMessageBox.question(
                self.window,
                "Konfirmasi Hapus",
                f"Apakah Anda yakin ingin menghapus data ini?\n\n"
                f"ID: {daya_data[0]['id_daya']}\n"
                f"Daya: {daya_data[0]['daya']}\n"
                f"Jenis: {daya_data[0]['jenis_daya']}",
                QMessageBox.Yes | QMessageBox.No
            )
            
            if reply == QMessageBox.Yes:
                # Proses hapus
                success = Daya.delete_data(daya_id)
                
                if success:
                    QMessageBox.information(
                        self.window,
                        "Sukses",
                        "Data berhasil dihapus!"
                    )
                    # Refresh table
                    self.load_table_data()
                else:
                    QMessageBox.critical(
                        self.window,
                        "Error",
                        "Gagal menghapus data. Data mungkin sedang digunakan."
                    )
                    
        except Exception as e:
            QMessageBox.critical(self.window, "Error", f"Gagal menghapus data: {str(e)}")


    def show_edit_daya_form(self, daya_id):
        """Menampilkan form edit daya"""
        self.edit_daya_form = FormUpdateDaya()
        self.edit_daya_form.show()
        self.edit_daya_form.ui.BtnSubmit.clicked.connect(self.edit_daya_form.ui.submit_daya)

        
    