# -*- coding: utf-8 -*-

from PyQt5 import QtCore, QtGui, QtWidgets

class Ui_TagihanPelanggan(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(1200, 800)
        MainWindow.setStyleSheet("background-color: #f5f7fa;")
        
        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")
        
        # --- HEADER ---
        self.header_frame = QtWidgets.QFrame(self.centralwidget)
        self.header_frame.setGeometry(QtCore.QRect(0, 0, 1200, 100))
        self.header_frame.setStyleSheet("""
            QFrame {
                background-color: #2c3e50;
                border-bottom: 4px solid #3498db;
            }
        """)
        self.header_frame.setObjectName("header_frame")
        
        self.LabelJudul = QtWidgets.QLabel(self.header_frame)
        self.LabelJudul.setGeometry(QtCore.QRect(20, 25, 1160, 50))
        font = QtGui.QFont()
        font.setFamily("Segoe UI")
        font.setPointSize(24)
        font.setBold(True)
        self.LabelJudul.setFont(font)
        self.LabelJudul.setStyleSheet("color: white;")
        self.LabelJudul.setAlignment(QtCore.Qt.AlignCenter)
        self.LabelJudul.setText("Riwayat Tagihan Saya")
        self.LabelJudul.setObjectName("LabelJudul")
        
        # --- CONTENT AREA ---
        self.content_frame = QtWidgets.QFrame(self.centralwidget)
        self.content_frame.setGeometry(QtCore.QRect(50, 130, 1100, 600))
        self.content_frame.setStyleSheet("""
            QFrame {
                background-color: white;
                border-radius: 10px;
                border: 1px solid #ddd;
            }
        """)
        
        # --- TABEL TAGIHAN ---
        self.tableWidget = QtWidgets.QTableWidget(self.content_frame)
        self.tableWidget.setGeometry(QtCore.QRect(20, 20, 1060, 500))
        font = QtGui.QFont()
        font.setPointSize(11)
        self.tableWidget.setFont(font)
        self.tableWidget.setStyleSheet("""
            QTableWidget {
                border: none;
                gridline-color: #f0f0f0;
            }
            QTableWidget::item {
                padding: 10px;
            }
            QHeaderView::section {
                background-color: #34495e;
                color: white;
                padding: 12px;
                border: none;
                font-weight: bold;
            }
        """)
        self.tableWidget.setAlternatingRowColors(True)
        self.tableWidget.setSelectionBehavior(QtWidgets.QAbstractItemView.SelectRows)
        self.tableWidget.setEditTriggers(QtWidgets.QAbstractItemView.NoEditTriggers)
        self.tableWidget.setObjectName("tableWidget")
        
        # Setup Kolom (7 Kolom)
        columns = [
            "ID Tagihan", "Periode", "Tarif/Daya", 
            "Meter Awal", "Meter Akhir", "Total Tagihan", "Status"
        ]
        self.tableWidget.setColumnCount(len(columns))
        self.tableWidget.setHorizontalHeaderLabels(columns)
        
        # Atur lebar kolom agar rapi
        header = self.tableWidget.horizontalHeader()
        header.setSectionResizeMode(0, QtWidgets.QHeaderView.ResizeToContents) # ID
        header.setSectionResizeMode(1, QtWidgets.QHeaderView.ResizeToContents) # Periode
        header.setSectionResizeMode(2, QtWidgets.QHeaderView.Stretch)          # Tarif
        header.setSectionResizeMode(5, QtWidgets.QHeaderView.ResizeToContents) # Total
        header.setSectionResizeMode(6, QtWidgets.QHeaderView.ResizeToContents) # Status

        # --- TOMBOL KEMBALI ---
        self.BtnBack = QtWidgets.QPushButton(self.content_frame)
        self.BtnBack.setGeometry(QtCore.QRect(20, 540, 150, 40))
        self.BtnBack.setStyleSheet("""
            QPushButton {
                background-color: #7f8c8d;
                color: white;
                border-radius: 5px;
                font-weight: bold;
                font-size: 14px;
            }
            QPushButton:hover { background-color: #95a5a6; }
        """)
        self.BtnBack.setText("Kembali")
        self.BtnBack.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))

        MainWindow.setCentralWidget(self.centralwidget)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)

if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    MainWindow = QtWidgets.QMainWindow()
    ui = Ui_TagihanPelanggan()
    ui.setupUi(MainWindow)
    MainWindow.show()
    sys.exit(app.exec_())