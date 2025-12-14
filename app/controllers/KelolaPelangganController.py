from PyQt5 import QtWidgets, QtCore
from PyQt5.QtWidgets import QMainWindow, QTableWidgetItem, QFileDialog, QMessageBox
from app.views.Admin.kelola_pelanggan import Ui_KelolaPelanggan
from app.services.Pelanggan_services import PelangganServices

# Import Library PDF
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from datetime import datetime

class KelolaPelangganController:
    def __init__(self, dashboardController):
        self.dashboardController = dashboardController
        self.current_data = [] # Menyimpan data yang sedang aktif untuk dicetak
        
    def start(self):
        self.dashboardController.window.hide()
        self.window = QMainWindow()
        self.ui = Ui_KelolaPelanggan()
        self.ui.setupUi(self.window)
        self.window.show()
        
        # Event Listeners
        self.ui.BtnBack.clicked.connect(self.goBack)
        self.ui.BtnSearch.clicked.connect(self.handle_search)
        
        # Pastikan Anda punya tombol BtnCetak di UI, atau ganti nama button sesuai UI Anda
        # self.ui.BtnCetak.clicked.connect(self.cetak_laporan_pdf)
        self.ui.BtnCetak.clicked.connect(self.cetak_laporan_pdf)
        # Jika belum ada tombolnya di UI, kode ini akan error. 
        # Uncomment baris di atas jika tombol sudah ada.
        
        # Load Data Awal
        self.load_data()

    def goBack(self):
        self.window.close()
        self.dashboardController.window.show()

    def load_data(self, data_list=None):
        """Memuat data ke tabel"""
        try:
            if data_list is None:
                # Ambil semua data
                customers = PelangganServices.get_all_pelanggan()
            else:
                # Ambil data hasil search
                customers = data_list
            
            # Simpan data ke variabel class agar bisa diakses fungsi cetak
            self.current_data = customers 
            
            self.ui.tableWidget.setRowCount(len(customers))
            
            for row, data in enumerate(customers):
                # 0: ID
                self.ui.tableWidget.setItem(row, 0, QTableWidgetItem(str(data['id_pelanggan'])))
                # 1: Nama
                self.ui.tableWidget.setItem(row, 1, QTableWidgetItem(data['nama']))
                # 2: Username
                self.ui.tableWidget.setItem(row, 2, QTableWidgetItem(data['username']))
                # 3: Email
                self.ui.tableWidget.setItem(row, 3, QTableWidgetItem(data['email']))
                # 4: Daya (Concat dari Query)
                self.ui.tableWidget.setItem(row, 4, QTableWidgetItem(data['info_daya']))
                # 5: KWh Meter
                self.ui.tableWidget.setItem(row, 5, QTableWidgetItem(str(data['kwh_terakhir'])))
                
        except Exception as e:
            print("Error loading pelanggan table:", e)

    def handle_search(self):
        keyword = self.ui.search_input.text()
        if keyword:
            results = PelangganServices.search_pelanggan(keyword)
            self.load_data(results)
        else:
            self.load_data() # Reset ke semua data

    def cetak_laporan_pdf(self):
        """Fungsi untuk generate laporan pelanggan ke PDF"""
        if not self.current_data:
            QMessageBox.warning(self.window, "Data Kosong", "Tidak ada data pelanggan untuk dicetak.")
            return

        try:
            # 1. Dialog Simpan File
            filename, _ = QFileDialog.getSaveFileName(self.window, "Simpan Laporan", "Laporan_Pelanggan.pdf", "PDF Files (*.pdf)")
            
            if not filename:
                return # User cancel

            # 2. Setup Canvas
            c = canvas.Canvas(filename, pagesize=A4)
            width, height = A4
            
            # Helper untuk Header Tabel
            def draw_header(y_pos):
                c.setFont("Helvetica-Bold", 10)
                # Atur posisi kolom (x, y, text)
                c.drawString(30, y_pos, "ID")
                c.drawString(70, y_pos, "Nama Pelanggan")
                c.drawString(200, y_pos, "Username")
                c.drawString(300, y_pos, "Email")
                c.drawString(430, y_pos, "Daya")
                c.drawString(530, y_pos, "kWh")
                c.line(20, y_pos - 5, width - 20, y_pos - 5) # Garis bawah header
                return y_pos - 20

            # --- HALAMAN PERTAMA ---
            # Judul Laporan
            c.setFont("Helvetica-Bold", 16)
            c.drawCentredString(width/2, height - 50, "LAPORAN DATA PELANGGAN")
            
            c.setFont("Helvetica", 10)
            tgl_cetak = datetime.now().strftime("%d-%m-%Y %H:%M")
            c.drawRightString(width - 30, height - 70, f"Dicetak: {tgl_cetak}")
            
            # Setup posisi awal baris
            y = height - 100
            y = draw_header(y) # Gambar header tabel pertama kali
            
            # --- LOOP DATA ---
            c.setFont("Helvetica", 9)
            
            for item in self.current_data:
                # Cek apakah halaman penuh (margin bawah 50)
                if y < 50:
                    c.showPage() # Buat halaman baru
                    y = height - 50 # Reset posisi y ke atas
                    y = draw_header(y) # Gambar header lagi di halaman baru
                    c.setFont("Helvetica", 9) # Reset font

                # Gambar Baris Data
                # Pastikan data string agar tidak error
                c.drawString(30, y, str(item['id_pelanggan']))
                
                # Potong nama jika terlalu panjang agar tidak menumpuk
                nama = item['nama'] if len(item['nama']) < 20 else item['nama'][:17] + "..."
                c.drawString(70, y, nama)
                
                c.drawString(200, y, item['username'])
                
                # Potong email jika terlalu panjang
                email = item['email'] if len(item['email']) < 25 else item['email'][:22] + "..."
                c.drawString(300, y, email)
                
                c.drawString(430, y, str(item['info_daya']))
                c.drawString(530, y, str(item['kwh_terakhir']))
                
                y -= 15 # Pindah ke baris bawahnya

            # Simpan PDF
            c.save()
            QMessageBox.information(self.window, "Sukses", "Laporan berhasil dicetak!")

        except Exception as e:
            print(e)
            QMessageBox.critical(self.window, "Error", f"Gagal mencetak PDF: {e}")