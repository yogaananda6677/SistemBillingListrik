from PyQt5 import QtWidgets, QtGui
from PyQt5.QtWidgets import QMainWindow, QTableWidgetItem, QMessageBox, QWidget, QHBoxLayout, QPushButton
from PyQt5.QtCore import Qt
from app.views.Pelanggan.tagihan_pelanggan import Ui_TagihanPelanggan
from app.models.Tagihan import Tagihan
from app.models.Pembayaran import Pembayaran # Import Model Baru
# Import Dialog yang kita buat di langkah 2 (bisa ditaruh satu file atau import)
# from app.views.Pelanggan.dialog_bayar import DialogBayar 

# --- (Definisi Class DialogBayar bisa ditaruh disini jika mau satu file) ---
class DialogBayar(QtWidgets.QDialog):
    def __init__(self, parent=None, id_tagihan=None, total_tagihan=0):
        super().__init__(parent)
        self.setWindowTitle("Form Pembayaran")
        self.setFixedSize(350, 250)
        self.id_tagihan = id_tagihan
        
        layout = QtWidgets.QVBoxLayout()
        
        # Styling Label
        font_bold = QtGui.QFont()
        font_bold.setBold(True)
        
        lbl_id = QtWidgets.QLabel(f"ID Tagihan: {id_tagihan}")
        lbl_id.setFont(font_bold)
        layout.addWidget(lbl_id)
        
        lbl_total = QtWidgets.QLabel(f"Total yang harus dibayar:\nRp {total_tagihan:,}".replace(",", "."))
        lbl_total.setStyleSheet("font-size: 16px; color: #e74c3c; font-weight: bold; margin: 10px 0;")
        lbl_total.setAlignment(Qt.AlignCenter)
        layout.addWidget(lbl_total)
        
        layout.addWidget(QtWidgets.QLabel("Pilih Metode Pembayaran:"))
        self.comboMetode = QtWidgets.QComboBox()
        self.comboMetode.addItems(["Transfer Bank (BCA/Mandiri)", "E-Wallet (Dana/OVO)", "Virtual Account"])
        layout.addWidget(self.comboMetode)
        
        self.btnBayar = QtWidgets.QPushButton("Bayar Sekarang")
        self.btnBayar.setStyleSheet("background-color: #27ae60; color: white; font-weight: bold; padding: 10px; margin-top: 15px;")
        self.btnBayar.setCursor(Qt.PointingHandCursor)
        layout.addWidget(self.btnBayar)
        
        self.setLayout(layout)

# --- CONTROLLER UTAMA ---
class TagihanPelangganController:
    def __init__(self, dashboardController, id_pelanggan):
        self.dashboardController = dashboardController
        self.id_pelanggan = id_pelanggan
        
    def start(self):
        self.dashboardController.window.hide()
        self.window = QtWidgets.QMainWindow()
        self.ui = Ui_TagihanPelanggan()
        self.ui.setupUi(self.window)
        self.window.show()
        
        self.ui.BtnBack.clicked.connect(self.goBack)
        self.load_data()

    def goBack(self):
        self.window.close()
        self.dashboardController.window.show()

    def load_data(self):
        try:
            data_tagihan = Tagihan.ViewtagihanPelanggan(self.id_pelanggan)
            
            if not data_tagihan:
                self.ui.tableWidget.setRowCount(0)
                QMessageBox.information(self.window, "Info", "Belum ada tagihan yang belum dibayar.")
                return

            self.ui.tableWidget.setRowCount(len(data_tagihan))
            
            # --- UPDATE: Tambah 1 kolom untuk tombol Aksi ---
            self.ui.tableWidget.setColumnCount(8) 
            self.ui.tableWidget.setHorizontalHeaderLabels([
                "ID", "Periode", "Tarif", "Meter Awal", "Meter Akhir", "Total", "Status", "Aksi"
            ])
            
            nama_bulan = {1: "Januari", 2: "Februari", 3: "Maret", 4: "April", 5: "Mei", 6: "Juni", 7: "Juli", 8: "Agustus", 9: "September", 10: "Oktober", 11: "November", 12: "Desember"}

            for row_idx, row_data in enumerate(data_tagihan):
                # ... (Bagian pengisian kolom 0 - 6 sama seperti sebelumnya) ...
                
                # 1. ID Tagihan
                id_tagihan = row_data['id_tagihan']
                self.ui.tableWidget.setItem(row_idx, 0, QTableWidgetItem(str(id_tagihan)))
                
                # 2. Periode
                bln = nama_bulan.get(row_data['bulan'], str(row_data['bulan']))
                self.ui.tableWidget.setItem(row_idx, 1, QTableWidgetItem(f"{bln} {row_data['tahun']}"))
                
                # 3. Tarif
                self.ui.tableWidget.setItem(row_idx, 2, QTableWidgetItem(str(row_data['tarif'])))
                
                # 4. & 5. Meter
                self.ui.tableWidget.setItem(row_idx, 3, QTableWidgetItem(f"{row_data['kwh_awal']}"))
                self.ui.tableWidget.setItem(row_idx, 4, QTableWidgetItem(f"{row_data['kwh_terakhir']}"))
                
                # 6. Total
                total_val = int(row_data['total_tagihan'])
                item_total = QTableWidgetItem(f"Rp {total_val:,}".replace(",", "."))
                self.ui.tableWidget.setItem(row_idx, 5, item_total)
                
                # 7. Status
                status_str = row_data['status_tagihan']
                item_status = QTableWidgetItem(status_str.upper())
                if status_str.lower() == "belum bayar":
                    item_status.setForeground(Qt.red)
                self.ui.tableWidget.setItem(row_idx, 6, item_status)
                
                # --- 8. TOMBOL AKSI BAYAR ---
                # Kita hanya munculkan tombol bayar jika statusnya 'belum bayar'
                if status_str.lower() == 'belum bayar':
                    self.add_bayar_button(row_idx, id_tagihan, total_val)
                else:
                    self.ui.tableWidget.setItem(row_idx, 7, QTableWidgetItem("-"))

        except Exception as e:
            print("Error:", e)
            import traceback
            traceback.print_exc()

    def add_bayar_button(self, row, id_tagihan, total_tagihan):
        """Menambahkan tombol Bayar ke dalam sel tabel"""
        widget = QWidget()
        layout = QHBoxLayout(widget)
        layout.setContentsMargins(5, 2, 5, 2)
        
        btn_bayar = QPushButton("Bayar")
        btn_bayar.setCursor(Qt.PointingHandCursor)
        btn_bayar.setStyleSheet("""
            QPushButton {
                background-color: #3498db; 
                color: white; 
                border-radius: 4px;
                font-weight: bold;
            }
            QPushButton:hover { background-color: #2980b9; }
        """)
        
        # Kirim ID dan Total ke fungsi handle_bayar saat diklik
        btn_bayar.clicked.connect(lambda: self.open_dialog_bayar(id_tagihan, total_tagihan))
        
        layout.addWidget(btn_bayar)
        self.ui.tableWidget.setCellWidget(row, 7, widget)

    def open_dialog_bayar(self, id_tagihan, total_tagihan):
        """Membuka Popup Dialog Pembayaran"""
        self.dialog = DialogBayar(self.window, id_tagihan, total_tagihan)
        self.dialog.btnBayar.clicked.connect(lambda: self.proses_bayar(id_tagihan))
        self.dialog.exec_()

    def proses_bayar(self, id_tagihan):
        """Proses simpan ke database"""
        metode = self.dialog.comboMetode.currentText()
        
        # Konfirmasi
        reply = QMessageBox.question(
            self.dialog, "Konfirmasi", 
            f"Anda akan melakukan pembayaran via {metode}.\nLanjutkan?",
            QMessageBox.Yes | QMessageBox.No
        )
        
        if reply == QMessageBox.Yes:
            success = Pembayaran.bayar_tagihan(id_tagihan, metode)
            
            if success:
                QMessageBox.information(self.dialog, "Sukses", "Pembayaran Berhasil! Terima kasih.")
                self.dialog.close() # Tutup dialog
                self.load_data()    # Refresh tabel (data akan hilang karena status jadi 'lunas')
            else:
                QMessageBox.critical(self.dialog, "Gagal", "Terjadi kesalahan saat memproses pembayaran.")