# -*- coding: utf-8 -*-
from PyQt5 import QtCore, QtGui, QtWidgets

class Ui_RiwayatAdmin(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(1300, 850)
        MainWindow.setStyleSheet("background-color: #f5f7fa;")
        
        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")
        
        # --- HEADER ADMIN ---
        self.header_frame = QtWidgets.QFrame(self.centralwidget)
        self.header_frame.setGeometry(QtCore.QRect(0, 0, 1300, 100))
        self.header_frame.setStyleSheet("background-color: #2c3e50; border-bottom: 4px solid #3498db;")
        
        self.LabelJudul = QtWidgets.QLabel(self.header_frame)
        self.LabelJudul.setGeometry(QtCore.QRect(20, 25, 1260, 50))
        font = QtGui.QFont()
        font.setFamily("Segoe UI")
        font.setPointSize(24)
        font.setBold(True)
        self.LabelJudul.setFont(font)
        self.LabelJudul.setStyleSheet("color: white;")
        self.LabelJudul.setAlignment(QtCore.Qt.AlignCenter)
        self.LabelJudul.setText("Laporan Riwayat Pembayaran Masuk")
        
        # --- ACTION FRAME (SEARCH & FILTER & CETAK) ---
        self.action_frame = QtWidgets.QFrame(self.centralwidget)
        self.action_frame.setGeometry(QtCore.QRect(50, 120, 1200, 70))
        self.action_frame.setStyleSheet("background-color: white; border-radius: 10px; border: 1px solid #ddd;")
        
        # 1. Search Input
        self.input_search = QtWidgets.QLineEdit(self.action_frame)
        self.input_search.setGeometry(QtCore.QRect(20, 15, 300, 40))
        self.input_search.setPlaceholderText("Cari ID Pembayaran / Nama Pelanggan...")
        self.input_search.setStyleSheet("border: 1px solid #ccc; padding-left: 10px; border-radius: 5px;")
        
        # 2. Filter Bulan
        self.combo_bulan = QtWidgets.QComboBox(self.action_frame)
        self.combo_bulan.setGeometry(QtCore.QRect(340, 15, 150, 40))
        self.combo_bulan.setStyleSheet("border: 1px solid #ccc; padding-left: 10px; border-radius: 5px;")
        self.combo_bulan.addItem("Semua Bulan", 0)
        nama_bulan = ["Januari", "Februari", "Maret", "April", "Mei", "Juni", "Juli", "Agustus", "September", "Oktober", "November", "Desember"]
        for i, bulan in enumerate(nama_bulan, 1):
            self.combo_bulan.addItem(bulan, i)
            
        # 3. Filter Tahun
        self.spin_tahun = QtWidgets.QSpinBox(self.action_frame)
        self.spin_tahun.setGeometry(QtCore.QRect(510, 15, 100, 40))
        self.spin_tahun.setRange(2000, 2100)
        self.spin_tahun.setValue(2025) # Default tahun
        self.spin_tahun.setStyleSheet("border: 1px solid #ccc; padding-left: 10px; border-radius: 5px;")
        
        # 4. Tombol Filter / Cari
        self.BtnFilter = QtWidgets.QPushButton(self.action_frame)
        self.BtnFilter.setGeometry(QtCore.QRect(630, 15, 120, 40))
        self.BtnFilter.setText("Terapkan")
        self.BtnFilter.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.BtnFilter.setStyleSheet("background-color: #3498db; color: white; border-radius: 5px; font-weight: bold;")
        
        # 5. Tombol Cetak PDF
        self.BtnCetak = QtWidgets.QPushButton(self.action_frame)
        self.BtnCetak.setGeometry(QtCore.QRect(1050, 15, 130, 40))
        self.BtnCetak.setText("Cetak PDF")
        self.BtnCetak.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.BtnCetak.setStyleSheet("background-color: #27ae60; color: white; border-radius: 5px; font-weight: bold;")

        # --- CONTENT FRAME (TABLE) ---
        self.content_frame = QtWidgets.QFrame(self.centralwidget)
        self.content_frame.setGeometry(QtCore.QRect(50, 210, 1200, 560)) # Geser ke bawah sedikit
        self.content_frame.setStyleSheet("background-color: white; border-radius: 10px; border: 1px solid #ddd;")
        
        self.tableWidget = QtWidgets.QTableWidget(self.content_frame)
        self.tableWidget.setGeometry(QtCore.QRect(20, 20, 1160, 460))
        font = QtGui.QFont()
        font.setPointSize(10)
        self.tableWidget.setFont(font)
        self.tableWidget.setAlternatingRowColors(True)
        self.tableWidget.setSelectionBehavior(QtWidgets.QAbstractItemView.SelectRows)
        self.tableWidget.setEditTriggers(QtWidgets.QAbstractItemView.NoEditTriggers)
        self.tableWidget.setStyleSheet("QHeaderView::section { background-color: #34495e; color: white; padding: 10px; font-weight: bold; }")
        
        columns = ["ID Bayar", "Nama Pelanggan", "Periode Tagihan", "Total Masuk", "Tgl Pembayaran", "Metode"]
        self.tableWidget.setColumnCount(len(columns))
        self.tableWidget.setHorizontalHeaderLabels(columns)
        
        header = self.tableWidget.horizontalHeader()
        header.setSectionResizeMode(1, QtWidgets.QHeaderView.Stretch) 
        header.setSectionResizeMode(4, QtWidgets.QHeaderView.ResizeToContents) 
        
        # --- TOMBOL KEMBALI ---
        self.BtnBack = QtWidgets.QPushButton(self.content_frame)
        self.BtnBack.setGeometry(QtCore.QRect(20, 500, 150, 40))
        self.BtnBack.setText("Kembali")
        self.BtnBack.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.BtnBack.setStyleSheet("""
            QPushButton { background-color: #e74c3c; color: white; border-radius: 5px; font-weight: bold; }
            QPushButton:hover { background-color: #c0392b; }
        """)

        MainWindow.setCentralWidget(self.centralwidget)