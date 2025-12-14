from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QComboBox, QPushButton, QMessageBox

class DialogBayar(QDialog):
    def __init__(self, parent=None, id_tagihan=None, total_tagihan=0):
        super().__init__(parent)
        self.setWindowTitle("Form Pembayaran")
        self.setFixedSize(300, 250)
        self.id_tagihan = id_tagihan
        
        layout = QVBoxLayout()
        
        # Info Tagihan
        layout.addWidget(QLabel(f"ID Tagihan: {id_tagihan}"))
        layout.addWidget(QLabel(f"Total Bayar: Rp {total_tagihan:,}".replace(",", ".")))
        
        # Pilihan Metode
        layout.addWidget(QLabel("Metode Pembayaran:"))
        self.comboMetode = QComboBox()
        self.comboMetode.addItems(["Transfer Bank", "E-Wallet (OVO/Gopay)", "Kartu Kredit", "Minimarket"])
        layout.addWidget(self.comboMetode)
        
        # Tombol
        self.btnBayar = QPushButton("Bayar Sekarang")
        self.btnBayar.setStyleSheet("background-color: #27ae60; color: white; font-weight: bold; padding: 8px;")
        layout.addWidget(self.btnBayar)
        
        self.setLayout(layout)