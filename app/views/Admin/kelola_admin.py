# -*- coding: utf-8 -*-
from PyQt5 import QtCore, QtGui, QtWidgets

class Ui_KelolaAdmin(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(1200, 800)
        MainWindow.setStyleSheet("background-color: #f5f7fa;")
        
        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")
        
        # HEADER
        self.header_frame = QtWidgets.QFrame(self.centralwidget)
        self.header_frame.setGeometry(QtCore.QRect(0, 0, 1200, 100))
        self.header_frame.setStyleSheet("background-color: #2c3e50; border-bottom: 3px solid #3498db;")
        
        self.LabelJudul = QtWidgets.QLabel(self.header_frame)
        self.LabelJudul.setGeometry(QtCore.QRect(0, 25, 1200, 50))
        font = QtGui.QFont()
        font.setFamily("Segoe UI")
        font.setPointSize(26)
        font.setBold(True)
        self.LabelJudul.setFont(font)
        self.LabelJudul.setStyleSheet("color: white;")
        self.LabelJudul.setAlignment(QtCore.Qt.AlignCenter)
        self.LabelJudul.setText("Kelola Data Admin")
        
        # ACTION FRAME
        self.action_frame = QtWidgets.QFrame(self.centralwidget)
        self.action_frame.setGeometry(QtCore.QRect(50, 120, 1100, 80))
        self.action_frame.setStyleSheet("background-color: white; border-radius: 10px; border: 1px solid #ddd;")
        
        self.search_input = QtWidgets.QLineEdit(self.action_frame)
        self.search_input.setGeometry(QtCore.QRect(20, 20, 300, 40))
        self.search_input.setPlaceholderText("Cari nama/username...")
        self.search_input.setStyleSheet("border: 1px solid #ccc; padding: 5px; border-radius: 5px;")
        
        self.BtnSearch = QtWidgets.QPushButton(self.action_frame)
        self.BtnSearch.setGeometry(QtCore.QRect(330, 20, 100, 40))
        self.BtnSearch.setText("Cari")
        self.BtnSearch.setStyleSheet("background-color: #3498db; color: white; border-radius: 5px; font-weight: bold;")
        
        self.BtnTambah = QtWidgets.QPushButton(self.action_frame)
        self.BtnTambah.setGeometry(QtCore.QRect(950, 20, 130, 40))
        self.BtnTambah.setText("+ Tambah Admin")
        self.BtnTambah.setStyleSheet("background-color: #27ae60; color: white; border-radius: 5px; font-weight: bold;")
        
        # TABLE
        self.tableWidget = QtWidgets.QTableWidget(self.centralwidget)
        self.tableWidget.setGeometry(QtCore.QRect(50, 220, 1100, 500))
        self.tableWidget.setStyleSheet("background-color: white; border-radius: 10px;")
        self.tableWidget.setColumnCount(6)
        self.tableWidget.setHorizontalHeaderLabels(["ID", "Nama", "Username", "Email", "Jabatan", "Aksi"])
        header = self.tableWidget.horizontalHeader()
        header.setSectionResizeMode(1, QtWidgets.QHeaderView.Stretch)
        header.setSectionResizeMode(3, QtWidgets.QHeaderView.Stretch)
        
        # BTN BACK
        self.BtnBack = QtWidgets.QPushButton(self.centralwidget)
        self.BtnBack.setGeometry(QtCore.QRect(50, 740, 100, 40))
        self.BtnBack.setText("Kembali")
        self.BtnBack.setStyleSheet("background-color: #e74c3c; color: white; border-radius: 5px;")

        MainWindow.setCentralWidget(self.centralwidget)


        