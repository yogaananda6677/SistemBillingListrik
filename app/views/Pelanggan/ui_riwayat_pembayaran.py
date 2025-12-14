# -*- coding: utf-8 -*-
from PyQt5 import QtCore, QtGui, QtWidgets

class Ui_RiwayatPembayaran(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(1200, 800)
        MainWindow.setStyleSheet("background-color: #f5f7fa;")
        
        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")
        
        # HEADER
        self.header_frame = QtWidgets.QFrame(self.centralwidget)
        self.header_frame.setGeometry(QtCore.QRect(0, 0, 1200, 100))
        self.header_frame.setStyleSheet("background-color: #27ae60; border-bottom: 4px solid #2ecc71;") 
        
        self.LabelJudul = QtWidgets.QLabel(self.header_frame)
        self.LabelJudul.setGeometry(QtCore.QRect(20, 25, 1160, 50))
        font = QtGui.QFont()
        font.setFamily("Segoe UI")
        font.setPointSize(24)
        font.setBold(True)
        self.LabelJudul.setFont(font)
        self.LabelJudul.setStyleSheet("color: white;")
        self.LabelJudul.setAlignment(QtCore.Qt.AlignCenter)
        self.LabelJudul.setText("Riwayat Pembayaran")
        
        # CONTENT
        self.content_frame = QtWidgets.QFrame(self.centralwidget)
        self.content_frame.setGeometry(QtCore.QRect(50, 130, 1100, 600))
        self.content_frame.setStyleSheet("background-color: white; border-radius: 10px; border: 1px solid #ddd;")
        
        # TABLE
        self.tableWidget = QtWidgets.QTableWidget(self.content_frame)
        self.tableWidget.setGeometry(QtCore.QRect(20, 20, 1060, 500))
        font = QtGui.QFont()
        font.setPointSize(10)
        self.tableWidget.setFont(font)
        self.tableWidget.setAlternatingRowColors(True)
        self.tableWidget.setSelectionBehavior(QtWidgets.QAbstractItemView.SelectRows)
        self.tableWidget.setEditTriggers(QtWidgets.QAbstractItemView.NoEditTriggers)
        self.tableWidget.setStyleSheet("""
            QHeaderView::section {
                background-color: #2c3e50; color: white; padding: 10px; font-weight: bold;
            }
        """)
        
        # --- UPDATE KOLOM (Tambah 'Aksi') ---
        columns = ["ID", "Periode", "Tarif", "Meter Awal", "Meter Akhir", "Total Bayar", "Tgl Bayar", "Metode", "Aksi"]
        self.tableWidget.setColumnCount(len(columns))
        self.tableWidget.setHorizontalHeaderLabels(columns)
        
        # Resize Mode
        header = self.tableWidget.horizontalHeader()
        header.setSectionResizeMode(1, QtWidgets.QHeaderView.ResizeToContents)
        header.setSectionResizeMode(2, QtWidgets.QHeaderView.Stretch)
        header.setSectionResizeMode(6, QtWidgets.QHeaderView.ResizeToContents)
        header.setSectionResizeMode(7, QtWidgets.QHeaderView.ResizeToContents)
        # Kolom Aksi
        header.setSectionResizeMode(8, QtWidgets.QHeaderView.ResizeToContents)

        # TOMBOL KEMBALI
        self.BtnBack = QtWidgets.QPushButton(self.content_frame)
        self.BtnBack.setGeometry(QtCore.QRect(20, 540, 150, 40))
        self.BtnBack.setText("Kembali")
        self.BtnBack.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.BtnBack.setStyleSheet("""
            QPushButton { background-color: #7f8c8d; color: white; border-radius: 5px; font-weight: bold; }
            QPushButton:hover { background-color: #95a5a6; }
        """)

        MainWindow.setCentralWidget(self.centralwidget)