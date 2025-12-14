from PyQt5 import QtWidgets
from PyQt5.QtWidgets import QMainWindow, QMessageBox, QTableWidgetItem, QWidget, QHBoxLayout, QPushButton
from PyQt5.QtCore import Qt
from app.views.Admin.tagihan_pelanggan import Ui_MainWindow
from app.services.Tagihan_services import Tagihan_services
from app.views.Admin.form_update_tagihan import Ui_FormUpdateTagihanDialog as FormUpdateTagihan
from app.models.Tagihan import Tagihan
from PyQt5.QtWidgets import QDialog, QVBoxLayout, QHBoxLayout, QPushButton, QLabel, QLineEdit, QComboBox, QMessageBox

class KelolaTagihanController(QMainWindow):

    def __init__(self, parent=None):
        super().__init__(parent)
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        # Hubungkan tombol & combobox
        self.ui.BtnSearch.clicked.connect(self.loadTable)
        self.ui.BtnLogout.clicked.connect(self.kembali)

        self.ui.controller = self  # Inisialisasi controller di UI

        self.setupComboBoxes()
        self.loadTable()

    # -----------------------------------------------------------
    def kembali(self):
        """Kembali ke halaman sebelumnya"""
        self.close()
        if self.parent():
            self.parent().show()

    # -----------------------------------------------------------
    def start(self):
        self.show()

    # -----------------------------------------------------------
    def setupComboBoxes(self):
        self.ui.PickStatus.clear()
        self.ui.PickStatus.addItem("")
        self.ui.PickStatus.addItem("LUNAS")
        self.ui.PickStatus.addItem("BELUM BAYAR")

        self.ui.PickBulan.clear()
        bulan = ["", "01","02","03","04","05","06","07","08","09","10","11","12"]
        self.ui.PickBulan.addItems(bulan)

        self.ui.PickTahun.clear()
        self.ui.PickTahun.addItem("")
        for t in range(2020, 2031):
            self.ui.PickTahun.addItem(str(t))

    # -----------------------------------------------------------
    def loadTable(self):
        """Memuat data ke tabel dengan tombol aksi"""
        
        search = self.ui.InUsername.text()
        status = self.ui.PickStatus.currentText()
        bulan   = self.ui.PickBulan.currentText()
        tahun   = self.ui.PickTahun.currentText()

        # Debug filter

        data = Tagihan_services.get_all_tagihan(
            username=search,
            status=status,
            bulan=bulan,
            tahun=tahun
        )

        
        # Kosongkan tabel
        self.ui.tableWidget.setRowCount(0)
        
        # Isi data ke tabel
        for row_index, row in enumerate(data):
            
            # Tambah baris baru
            self.ui.tableWidget.insertRow(row_index)
            
            # Format data
            diskon = row.get("total_diskon", 0) or 0
            pajak = row.get("total_pajak", 0) or 0
            periode = f"{row.get('bulan', '')}/{row.get('tahun', '')}"
            
            # Siapkan nilai untuk setiap kolom
            values = [
                row.get("id_tagihan", ""),
                row.get("username", ""),
                row.get("tarif", ""),
                row.get("kwh_awal", ""),
                row.get("kwh_terakhir", ""),
                row.get("tagihan", ""),
                f"Rp {int(diskon):,}" if diskon else "Rp 0",
                f"Rp {int(pajak):,}" if pajak else "Rp 0",
                row.get("total_tagihan", ""),
                periode,
                row.get("status_tagihan", ""),
            ]
            
            # Isi kolom 0-10 dengan data
            for col in range(11):
                value = str(values[col]) if col < len(values) else ""
                item = QTableWidgetItem(value)
                
                # Atur alignment untuk kolom numerik
                if col in [0, 3, 4, 5, 6, 7, 8]:
                    item.setTextAlignment(Qt.AlignRight | Qt.AlignVCenter)
                
                self.ui.tableWidget.setItem(row_index, col, item)
            
            # Buat widget untuk kolom aksi (kolom 11)
            username = row.get("username", "")
            id_tagihan = row.get("id_tagihan", "")

            if id_tagihan:
                widget = QWidget()
                layout = QHBoxLayout(widget)
                layout.setContentsMargins(5, 5, 5, 5)
                layout.setSpacing(5)
                
                # Tombol Update
                btn_update = QPushButton("Update")
                btn_update.setFixedSize(80, 30)
                btn_update.setStyleSheet("""
                    QPushButton {
                        background-color: #4CAF50;
                        color: white;
                        border: none;
                        border-radius: 3px;
                        font-weight: bold;
                        font-size: 11px;
                    }
                    QPushButton:hover {
                        background-color: #45a049;
                    }
                """)
                # Gunakan lambda dengan argumen default
                btn_update.clicked.connect(lambda checked, id=id_tagihan , username=username: self.updateData(id, username))
                
                # Tombol Hapus
                btn_delete = QPushButton("Hapus")
                btn_delete.setFixedSize(80, 30)
                btn_delete.setStyleSheet("""
                    QPushButton {
                        background-color: #f44336;
                        color: white;
                        border: none;
                        border-radius: 3px;
                        font-weight: bold;
                        font-size: 11px;
                    }
                    QPushButton:hover {
                        background-color: #d32f2f;
                    }
                """)
                btn_delete.clicked.connect(lambda checked, id=id_tagihan: self.deleteData(id))
                
                layout.addWidget(btn_update)
                layout.addWidget(btn_delete)
                layout.addStretch()
                
                # Set widget ke kolom 11
                self.ui.tableWidget.setCellWidget(row_index, 11, widget)
        
    # -----------------------------------------------------------
    def deleteData(self, id_tagihan):
        """Menghapus data tagihan"""
        
        msg = QMessageBox.warning(
            self, "Konfirmasi",
            f"Apakah Anda yakin ingin menghapus tagihan ID: {id_tagihan}?",
            QMessageBox.Yes | QMessageBox.No, QMessageBox.No
        )
        
        if msg == QMessageBox.Yes:
            try:
                result = Tagihan_services.delete_tagihan(id_tagihan)
                if result:
                    QMessageBox.information(self, "Berhasil", "Data tagihan berhasil dihapus")
                    # Refresh tabel
                    self.loadTable()
                else:
                    QMessageBox.warning(self, "Gagal", "Gagal menghapus data tagihan")
            except Exception as e:
                QMessageBox.critical(self, "Error", f"Terjadi kesalahan: {str(e)}")

    # -----------------------------------------------------------


    def updateData(self, id_tagihan, username):
        """Update data tagihan menggunakan QDialog (modal)"""
        data = Tagihan_services.get_data_for_update(id_tagihan)
        if not data:
            QMessageBox.warning(self, "Gagal", "Gagal mengambil data tagihan")
            return

        bulan = str(data["bulan"])
        tahun = str(data["tahun"])

  
        # Buat dialog
        dialog = QDialog(self)
        dialog.setWindowTitle("Update Tagihan")
        dialog.setModal(True)  # Modal dialog
        
        # Buat layout
        layout = QVBoxLayout(dialog)
        
        # Buat form di dalam dialog
        update_form = FormUpdateTagihan()
        update_form.setupUi(dialog)
        
        # Setup UI
        update_form.InUsername.setVisible(False)
        update_form.InUsername_2.setVisible(False)
        
        update_form.PickRole_2.addItems([str(i) for i in range(1,13)])
        update_form.PickRole.addItems([str(i) for i in range(2020,2031)])
        update_form.PickRole_2.setCurrentText(bulan)
        update_form.PickRole.setCurrentText(tahun)
        
        # Connect tombol Back untuk reject dialog
        update_form.BtnBack.clicked.connect(dialog.reject)
        
        def handle_submit():
            new_bulan = update_form.PickRole_2.currentText()
            new_tahun = update_form.PickRole.currentText()
            # Cek duplikat
            if Tagihan_services.tagihan_verivikasi_update(new_bulan, new_tahun, username):
                QMessageBox.warning(dialog, "Error", "Tagihan sudah dibuat.")
                return  # Hentikan proses update

            
            result = Tagihan.update_data(id_tagihan, new_bulan, new_tahun)

        
            if result:
                QMessageBox.information(dialog, "Sukses", "Tagihan berhasil diupdate")
                dialog.accept()
                self.loadTable()
            else:
                QMessageBox.warning(dialog, "Gagal", "Gagal mengupdate data")
        
        update_form.BtnSubmit.clicked.connect(handle_submit)
        
        # Tampilkan dialog
        dialog.exec_()



    