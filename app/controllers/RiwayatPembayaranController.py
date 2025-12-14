from PyQt5 import QtWidgets, QtGui
from PyQt5.QtWidgets import (QTableWidgetItem, QMessageBox, QPushButton, QWidget, 
                             QHBoxLayout, QFileDialog, QLabel, QVBoxLayout, 
                             QFrame, QFormLayout, QDialog)
from PyQt5.QtCore import Qt
from app.views.Pelanggan.ui_riwayat_pembayaran import Ui_RiwayatPembayaran
from app.models.Pembayaran import Pembayaran 

# Import library PDF
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
import random
from datetime import datetime
from app.session.session_manager import Session

# =========================================================================
# 1. CLASS UI MANUL (Hardcode) UNTUK PREVIEW NOTA
# =========================================================================
class Ui_PreviewNota(object):
    def setupUi(self, PreviewNota):
        PreviewNota.setObjectName("PreviewNota")
        PreviewNota.resize(450, 700)
        
        # Buat Layout Utama
        self.layout_utama = QVBoxLayout(PreviewNota)
        
        # Judul
        lbl_judul = QLabel("PRATINJAU NOTA")
        lbl_judul.setAlignment(Qt.AlignCenter)
        lbl_judul.setStyleSheet("font-size: 16pt; font-weight: bold; margin-bottom: 10px;")
        self.layout_utama.addWidget(lbl_judul)

        # Frame Data
        self.frame_data = QFrame(PreviewNota)
        self.frame_data.setFrameShape(QFrame.StyledPanel)
        self.formLayout = QFormLayout(self.frame_data)
        self.formLayout.setLabelAlignment(Qt.AlignLeft)
        
        # --- DEFINISI WIDGET LABEL (Penting: Harus ada 'self.') ---
        
        self.LblIDTagihan = QLabel("-")
        self.formLayout.addRow("ID Tagihan:", self.LblIDTagihan)
        
        self.LblPeriode = QLabel("-")
        self.formLayout.addRow("Periode:", self.LblPeriode)
        
        self.LblTarif = QLabel("-")
        self.formLayout.addRow("Tarif / Daya:", self.LblTarif)
        
        self.LblStandMeter = QLabel("-")
        self.formLayout.addRow("Stand Meter:", self.LblStandMeter)
        
        self.LblPemakaian = QLabel("-")
        self.formLayout.addRow("Pemakaian:", self.LblPemakaian)
        
        self.LblTglBayar = QLabel("-")
        self.formLayout.addRow("Tgl Bayar:", self.LblTglBayar)
        
        self.LblMetode = QLabel("-")
        self.formLayout.addRow("Metode:", self.LblMetode)
        
        # Garis Pembatas
        line = QFrame()
        line.setFrameShape(QFrame.HLine)
        line.setFrameShadow(QFrame.Sunken)
        self.formLayout.addRow(line)

        self.LblTotalBayar = QLabel("Rp 0")
        self.LblTotalBayar.setStyleSheet("font-weight: bold; font-size: 14pt; color: #27ae60;")
        self.formLayout.addRow("TOTAL BAYAR:", self.LblTotalBayar)
        
        self.layout_utama.addWidget(self.frame_data)
        
        # --- TOKEN LISTRIK ---
        lbl_token_title = QLabel("TOKEN LISTRIK (20 Digit)")
        lbl_token_title.setAlignment(Qt.AlignCenter)
        lbl_token_title.setStyleSheet("font-weight: bold; margin-top: 20px;")
        self.layout_utama.addWidget(lbl_token_title)
        
        self.LblTokenListrik = QLabel("XXXX XXXX XXXX XXXX XXXX")
        self.LblTokenListrik.setAlignment(Qt.AlignCenter)
        self.LblTokenListrik.setStyleSheet("""
            font-family: monospace;
            font-size: 18pt; 
            font-weight: bold; 
            color: #c0392b; 
            background-color: #ecf0f1; 
            padding: 10px; 
            border: 2px dashed #bdc3c7;
        """)
        self.LblTokenListrik.setTextInteractionFlags(Qt.TextSelectableByMouse)
        self.layout_utama.addWidget(self.LblTokenListrik)
        
        # Spacer agar tombol ada di bawah
        self.layout_utama.addStretch()
        
        # Tombol Cetak
        self.BtnCetakPDF = QPushButton("Simpan PDF / Cetak")
        self.BtnCetakPDF.setCursor(Qt.PointingHandCursor)
        self.BtnCetakPDF.setStyleSheet("""
            QPushButton {
                background-color: #2980b9; 
                color: white; 
                font-weight: bold; 
                padding: 10px; 
                border-radius: 5px;
            }
            QPushButton:hover { background-color: #3498db; }
        """)
        self.layout_utama.addWidget(self.BtnCetakPDF)


# =========================================================================
# 2. CONTROLLER PREVIEW (Hanya 1 Definisi)
# =========================================================================
class PreviewNotaController:
    def __init__(self, parent_window, data_pembayaran):
        self.parent_window = parent_window
        self.data = data_pembayaran
        self.token_listrik = self.generate_token()
        
    def generate_token(self):
        """Generate 20 digit angka acak"""
        digits = [str(random.randint(0, 9)) for _ in range(20)]
        # Format: xxxx xxxx xxxx xxxx xxxx
        return " ".join(["".join(digits[i:i+4]) for i in range(0, 20, 4)])

    def start(self):
        # Gunakan QDialog agar tampil sebagai Popup Modal
        self.window = QDialog(self.parent_window)
        self.window.setWindowTitle("Pratinjau Nota Pembayaran")
        
        # Setup UI
        self.ui = Ui_PreviewNota() 
        self.ui.setupUi(self.window)
        
        # Load Data
        self.load_data()
        
        # Connect Button
        self.ui.BtnCetakPDF.clicked.connect(self.cetak_nota_pdf)
        
        # Tampilkan
        self.window.exec_() 
        
    def load_data(self):
        try:
            # Hitung pemakaian
            pakai = int(self.data['kwh_terakhir']) - int(self.data['kwh_awal'])
            total_rp = f"Rp {int(self.data['total_tagihan']):,}".replace(",", ".")
            
            # Set Text ke Label UI
            self.ui.LblIDTagihan.setText(str(self.data['id_tagihan']))
            self.ui.LblPeriode.setText(f"{self.data['bulan']} / {self.data['tahun']}")
            self.ui.LblTarif.setText(str(self.data['tarif']))
            self.ui.LblStandMeter.setText(f"{self.data['kwh_awal']} - {self.data['kwh_terakhir']}")
            self.ui.LblPemakaian.setText(f"{pakai} kWh")
            self.ui.LblTglBayar.setText(str(self.data['tanggal_pembayaran']))
            self.ui.LblMetode.setText(str(self.data['metode_pembayaran']))
            self.ui.LblTotalBayar.setText(total_rp)
            
            # Set Token
            self.ui.LblTokenListrik.setText(self.token_listrik)
            
        except Exception as e:
            print("Error load data preview:", e)
            QMessageBox.warning(self.window, "Data Error", "Gagal memuat sebagian data.")

    def cetak_nota_pdf(self):
        try:
            nama_file = f"Struk_PLN_{self.data['id_tagihan']}.pdf"
            filename, _ = QFileDialog.getSaveFileName(self.window, "Simpan PDF", nama_file, "PDF Files (*.pdf)")
            
            if not filename:
                return 

            c = canvas.Canvas(filename, pagesize=A4)
            width, height = A4
            
            # --- ISI PDF ---
            margin = 50
            y = height - margin
            
            # Header
            c.setFont("Helvetica-Bold", 16)
            c.drawCentredString(width/2, y, "STRUK PEMBAYARAN LISTRIK")
            y -= 25
            c.setFont("Helvetica", 10)
            c.drawCentredString(width/2, y, "PT. PLN (PERSERO)")
            y -= 20
            c.line(margin, y, width - margin, y)
            y -= 30
            
            # Isi Data
            c.setFont("Courier", 11) # Font monospace agar rapi
            
            def cetak_baris(label, isi, y_pos):
                c.drawString(margin + 20, y_pos, label)
                c.drawString(margin + 150, y_pos, ": " + str(isi))
                return y_pos - 20
            name_user = Session.get_user()
            y = cetak_baris("NAMA", name_user.name, y)
            y = cetak_baris("ID TAGIHAN", self.data['id_tagihan'], y)
            y = cetak_baris("TGL BAYAR", self.data['tanggal_pembayaran'], y)
            y = cetak_baris("PERIODE", f"{self.data['bulan']}/{self.data['tahun']}", y)
            y = cetak_baris("TARIF/DAYA", self.data['tarif'], y)
            y = cetak_baris("STAND METER", f"{self.data['kwh_awal']} - {self.data['kwh_terakhir']}", y)
            y = cetak_baris("PEMAKAIAN", f"{int(self.data['kwh_terakhir']) - int(self.data['kwh_awal'])} kWh", y)
            y -= 10
            c.line(margin, y, width - margin, y)
            y -= 20
            
            # Total
            c.setFont("Helvetica-Bold", 12)
            c.drawString(margin + 20, y, "RP TAGIHAN")
            c.drawRightString(width - margin - 20, y, f"Rp {int(self.data['total_tagihan']):,}".replace(",", "."))
            y -= 40
            
            # Token
            c.setFont("Helvetica-Bold", 14)
            c.drawCentredString(width/2, y, "TOKEN LISTRIK")
            y -= 25
            c.setFont("Courier-Bold", 16)
            c.drawCentredString(width/2, y, self.token_listrik)
            y -= 50
            
            # Footer
            c.setFont("Helvetica-Oblique", 8)
            c.drawCentredString(width/2, 50, "Struk ini adalah bukti pembayaran yang sah.")
            
            c.save()
            QMessageBox.information(self.window, "Berhasil", "Nota berhasil disimpan!")
            self.window.close() # Tutup dialog setelah simpan
            
        except Exception as e:
            QMessageBox.critical(self.window, "Error PDF", str(e))


# =========================================================================
# 3. CONTROLLER UTAMA (RiwayatPembayaran)
# =========================================================================
class RiwayatPembayaranController:
    def __init__(self, dashboardController, id_pelanggan):
        self.dashboardController = dashboardController
        self.id_pelanggan = id_pelanggan
        
    def start(self):
        self.dashboardController.window.hide()
        self.window = QtWidgets.QMainWindow()
        self.ui = Ui_RiwayatPembayaran()
        self.ui.setupUi(self.window)
        self.window.show()
        
        self.ui.BtnBack.clicked.connect(self.goBack)
        self.load_data()

    def goBack(self):
        self.window.close()
        self.dashboardController.window.show()

    def load_data(self):
        try:
            data_riwayat = Pembayaran.get_riwayat_pembayaran(self.id_pelanggan)
            
            if not data_riwayat:
                self.ui.tableWidget.setRowCount(0)
                QMessageBox.information(self.window, "Info", "Belum ada riwayat pembayaran.")
                return

            self.ui.tableWidget.setRowCount(len(data_riwayat))
            
            nama_bulan = {1: "Jan", 2: "Feb", 3: "Mar", 4: "Apr", 5: "Mei", 6: "Jun", 7: "Jul", 8: "Agu", 9: "Sep", 10: "Okt", 11: "Nov", 12: "Des"}

            for row_idx, row_data in enumerate(data_riwayat):
                # 1. ID
                self.ui.tableWidget.setItem(row_idx, 0, QTableWidgetItem(str(row_data['id_tagihan'])))
                # 2. Periode
                bln = nama_bulan.get(row_data['bulan'], str(row_data['bulan']))
                self.ui.tableWidget.setItem(row_idx, 1, QTableWidgetItem(f"{bln} {row_data['tahun']}"))
                # 3. Tarif
                self.ui.tableWidget.setItem(row_idx, 2, QTableWidgetItem(str(row_data['tarif'])))
                # 4 & 5 Meter
                self.ui.tableWidget.setItem(row_idx, 3, QTableWidgetItem(str(row_data['kwh_awal'])))
                self.ui.tableWidget.setItem(row_idx, 4, QTableWidgetItem(str(row_data['kwh_terakhir'])))
                # 6. Total
                total_val = int(row_data['total_tagihan'])
                item_total = QTableWidgetItem(f"Rp {total_val:,}".replace(",", "."))
                item_total.setTextAlignment(Qt.AlignRight | Qt.AlignVCenter)
                self.ui.tableWidget.setItem(row_idx, 5, item_total)
                # 7. Tgl
                self.ui.tableWidget.setItem(row_idx, 6, QTableWidgetItem(str(row_data['tanggal_pembayaran'])))
                # 8. Metode
                self.ui.tableWidget.setItem(row_idx, 7, QTableWidgetItem(str(row_data['metode_pembayaran'])))
                
                # 9. Button Preview
                self.add_cetak_button(row_idx, row_data)

        except Exception as e:
            print("Error loading riwayat:", e)

    def add_cetak_button(self, row, row_data):
        widget = QWidget()
        layout = QHBoxLayout(widget)
        layout.setContentsMargins(5, 2, 5, 2)
        
        btn_cetak = QPushButton("Lihat Nota")
        btn_cetak.setCursor(Qt.PointingHandCursor)
        btn_cetak.setStyleSheet("""
            QPushButton {
                background-color: #27ae60; color: white; border-radius: 4px; font-weight: bold; padding: 4px;
            }
            QPushButton:hover { background-color: #2ecc71; }
        """)
        
        # Pass row_data ke preview
        btn_cetak.clicked.connect(lambda _, data=row_data: self.preview_nota(data))
        
        layout.addWidget(btn_cetak)
        self.ui.tableWidget.setCellWidget(row, 8, widget)

    def preview_nota(self, data):
        # Jalankan controller preview
        preview = PreviewNotaController(self.window, data)
        preview.start()