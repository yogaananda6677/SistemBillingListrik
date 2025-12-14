from PyQt5 import QtWidgets, QtGui
from PyQt5.QtWidgets import QTableWidgetItem, QMessageBox, QFileDialog
from PyQt5.QtCore import Qt
from datetime import datetime

# Import View dan Model
from app.views.Admin.ui_riwayat_admin import Ui_RiwayatAdmin
from app.models.Pembayaran import Pembayaran

# Import Library ReportLab untuk PDF
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4, landscape

class AdminRiwayatController:
    def __init__(self, dashboardController):
        self.dashboardController = dashboardController
        self.current_data = [] # Untuk menyimpan data yang sedang tampil (agar bisa dicetak)
        
    def start(self):
        self.dashboardController.window.hide()
        self.window = QtWidgets.QMainWindow()
        self.ui = Ui_RiwayatAdmin()
        self.ui.setupUi(self.window)
        
        # Set Default Tahun ke Tahun Sekarang
        self.ui.spin_tahun.setValue(datetime.now().year)
        
        self.window.show()
        
        # Event Connect
        self.ui.BtnBack.clicked.connect(self.goBack)
        self.ui.BtnFilter.clicked.connect(self.load_data) # Tombol Terapkan Filter
        self.ui.BtnCetak.clicked.connect(self.cetak_laporan) # Tombol Cetak PDF
        
        # Load Data Awal
        self.load_data()

    def goBack(self):
        self.window.close()
        self.dashboardController.window.show()

    def load_data(self):
        """Memuat data berdasarkan filter input"""
        try:
            # 1. Ambil nilai filter dari UI
            keyword = self.ui.input_search.text()
            
            # Ambil data dari combobox (itemData menyimpan angka bulan 1-12, atau 0)
            bulan_idx = self.ui.combo_bulan.currentIndex()
            bulan_val = self.ui.combo_bulan.itemData(bulan_idx) 
            
            tahun_val = self.ui.spin_tahun.value()

            # 2. Panggil Model dengan parameter
            # get_filtered_riwayat harus sudah ditambahkan di Model Pembayaran
            data_riwayat = Pembayaran.get_filtered_riwayat(keyword, bulan_val, tahun_val)
            
            # Simpan ke variabel class untuk keperluan cetak
            self.current_data = data_riwayat

            # 3. Tampilkan di Tabel
            self.ui.tableWidget.setRowCount(0) # Reset tabel
            
            if not data_riwayat:
                QMessageBox.information(self.window, "Info", "Data tidak ditemukan dengan filter tersebut.")
                return

            self.ui.tableWidget.setRowCount(len(data_riwayat))
            
            nama_bulan_map = {1: "Jan", 2: "Feb", 3: "Mar", 4: "Apr", 5: "Mei", 6: "Jun", 7: "Jul", 8: "Agu", 9: "Sep", 10: "Okt", 11: "Nov", 12: "Des"}

            for row_idx, row_data in enumerate(data_riwayat):
                # 0. ID
                self.ui.tableWidget.setItem(row_idx, 0, QTableWidgetItem(str(row_data['id_pembayaran'])))
                
                # 1. Nama Pelanggan
                self.ui.tableWidget.setItem(row_idx, 1, QTableWidgetItem(str(row_data['nama_pelanggan'])))
                
                # 2. Periode
                bln = nama_bulan_map.get(row_data['bulan'], str(row_data['bulan']))
                self.ui.tableWidget.setItem(row_idx, 2, QTableWidgetItem(f"{bln} {row_data['tahun']}"))
                
                # 3. Total (Format Rp)
                total_val = int(row_data['total_tagihan'])
                item_total = QTableWidgetItem(f"Rp {total_val:,}".replace(",", "."))
                item_total.setTextAlignment(Qt.AlignRight | Qt.AlignVCenter)
                self.ui.tableWidget.setItem(row_idx, 3, item_total)
                
                # 4. Tgl Bayar
                self.ui.tableWidget.setItem(row_idx, 4, QTableWidgetItem(str(row_data['tanggal_pembayaran'])))
                
                # 5. Metode
                self.ui.tableWidget.setItem(row_idx, 5, QTableWidgetItem(str(row_data['metode_pembayaran'])))

        except Exception as e:
            print("Error loading admin riwayat:", e)
            import traceback
            traceback.print_exc()

    def cetak_laporan(self):
        """Mencetak data yang sedang tampil (filtered) ke PDF"""
        if not self.current_data:
            QMessageBox.warning(self.window, "Kosong", "Tidak ada data untuk dicetak.")
            return

        try:
            filename, _ = QFileDialog.getSaveFileName(self.window, "Simpan Laporan PDF", "Laporan_Pembayaran.pdf", "PDF Files (*.pdf)")
            
            if not filename:
                return

            # Setup Canvas (Landscape agar muat tabel lebar)
            c = canvas.Canvas(filename, pagesize=landscape(A4))
            width, height = landscape(A4)
            
            # Judul
            c.setFont("Helvetica-Bold", 16)
            c.drawCentredString(width/2, height - 50, "LAPORAN RIWAYAT PEMBAYARAN")
            
            # Sub-judul (Info Filter)
            c.setFont("Helvetica", 10)
            tgl_cetak = datetime.now().strftime("%d-%m-%Y %H:%M")
            c.drawString(50, height - 80, f"Tanggal Cetak: {tgl_cetak}")
            
            # Helper Header Tabel
            def draw_header(y):
                c.setFont("Helvetica-Bold", 10)
                c.drawString(30, y, "ID")
                c.drawString(80, y, "Pelanggan")
                c.drawString(250, y, "Periode")
                c.drawString(350, y, "Total")
                c.drawString(450, y, "Tgl Bayar")
                c.drawString(600, y, "Metode")
                c.line(20, y-5, width-20, y-5)
                return y - 20

            y = height - 110
            y = draw_header(y)
            
            # Loop Data
            c.setFont("Helvetica", 9)
            total_pemasukan = 0
            
            for row in self.current_data:
                if y < 50: # Pindah halaman
                    c.showPage()
                    y = height - 50
                    y = draw_header(y)
                    c.setFont("Helvetica", 9)
                
                # ID
                c.drawString(30, y, str(row['id_pembayaran']))
                # Nama (potong jika panjang)
                nama = str(row['nama_pelanggan'])
                if len(nama) > 25: nama = nama[:22] + "..."
                c.drawString(80, y, nama)
                # Periode
                c.drawString(250, y, f"{row['bulan']}/{row['tahun']}")
                # Total
                rp = f"Rp {int(row['total_tagihan']):,}".replace(",", ".")
                c.drawString(350, y, rp)
                total_pemasukan += int(row['total_tagihan'])
                # Tgl
                c.drawString(450, y, str(row['tanggal_pembayaran']))
                # Metode
                c.drawString(600, y, str(row['metode_pembayaran']))
                
                y -= 15
                
            # Total Akhir
            c.line(20, y+5, width-20, y+5)
            c.setFont("Helvetica-Bold", 11)
            c.drawString(250, y-15, "TOTAL PEMASUKAN:")
            c.drawString(350, y-15, f"Rp {total_pemasukan:,}".replace(",", "."))
            
            c.save()
            QMessageBox.information(self.window, "Sukses", "Laporan PDF berhasil disimpan!")
            
        except Exception as e:
            print("Error printing PDF:", e)
            QMessageBox.critical(self.window, "Error", str(e))