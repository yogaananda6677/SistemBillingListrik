# -*- coding: utf-8 -*-

from PyQt5 import QtCore, QtGui, QtWidgets

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(1363, 920)
        MainWindow.setStyleSheet("""
            QMainWindow {
                background-color: #f5f7fa;
            }
        """)
        
        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")
        
        # Header Section
        self.header_frame = QtWidgets.QFrame(self.centralwidget)
        self.header_frame.setGeometry(QtCore.QRect(0, 0, 1363, 100))
        self.header_frame.setStyleSheet("""
            QFrame {
                background-color: #2c3e50;
                border-bottom: 3px solid #3498db;
            }
        """)
        self.header_frame.setObjectName("header_frame")
        
        # --- UBAH 1: Label Judul ---
        self.Registration_label = QtWidgets.QLabel(self.header_frame)
        self.Registration_label.setGeometry(QtCore.QRect(0, 20, 1363, 60))
        font = QtGui.QFont()
        font.setFamily("Segoe UI")
        font.setPointSize(28)
        font.setBold(True)
        font.setWeight(75)
        self.Registration_label.setFont(font)
        self.Registration_label.setStyleSheet("color: white;")
        self.Registration_label.setAlignment(QtCore.Qt.AlignCenter)
        self.Registration_label.setObjectName("Registration_label")
        
        # Search and Action Frame
        self.action_frame = QtWidgets.QFrame(self.centralwidget)
        self.action_frame.setGeometry(QtCore.QRect(100, 120, 1161, 80))
        self.action_frame.setStyleSheet("""
            QFrame {
                background-color: white;
                border-radius: 10px;
                border: 1px solid #ddd;
            }
        """)
        self.action_frame.setObjectName("action_frame")
        
        # Search Input
        self.search_input = QtWidgets.QLineEdit(self.action_frame)
        self.search_input.setGeometry(QtCore.QRect(30, 15, 400, 50))
        font = QtGui.QFont()
        font.setPointSize(12)
        self.search_input.setFont(font)
        self.search_input.setStyleSheet("""
            QLineEdit {
                border: 2px solid #ddd;
                border-radius: 8px;
                padding: 0 15px;
                background-color: white;
            }
            QLineEdit:focus {
                border: 2px solid #3498db;
            }
        """)
        # --- UBAH 2: Placeholder Text ---
        self.search_input.setPlaceholderText("Cari tarif...") 
        self.search_input.setObjectName("search_input")
        
        # Search Button
        self.BtnSearch = QtWidgets.QPushButton(self.action_frame)
        self.BtnSearch.setGeometry(QtCore.QRect(450, 15, 130, 50))
        font = QtGui.QFont()
        font.setPointSize(12)
        font.setBold(True)
        font.setWeight(75)
        self.BtnSearch.setFont(font)
        self.BtnSearch.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.BtnSearch.setStyleSheet("""
            QPushButton {
                border-radius: 8px;
                background-color: #3498db;
                color: white;
                border: none;
            }
            QPushButton:hover {
                background-color: #2980b9;
            }
            QPushButton:pressed {
                background-color: #21618c;
            }
        """)
        self.BtnSearch.setObjectName("BtnSearch")
        
        # Tambah Button
        self.BtnTambah = QtWidgets.QPushButton(self.action_frame)
        self.BtnTambah.setGeometry(QtCore.QRect(1010, 15, 130, 50))
        font = QtGui.QFont()
        font.setPointSize(12)
        font.setBold(True)
        font.setWeight(75)
        self.BtnTambah.setFont(font)
        self.BtnTambah.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.BtnTambah.setStyleSheet("""
            QPushButton {
                border-radius: 8px;
                background-color: #27ae60;
                color: white;
                border: none;
            }
            QPushButton:hover {
                background-color: #219653;
            }
            QPushButton:pressed {
                background-color: #1e8449;
            }
        """)
        self.BtnTambah.setObjectName("BtnTambah")
        
        # Table Frame
        self.table_frame = QtWidgets.QFrame(self.centralwidget)
        self.table_frame.setGeometry(QtCore.QRect(100, 220, 1161, 551))
        self.table_frame.setStyleSheet("""
            QFrame {
                background-color: white;
                border-radius: 10px;
                border: 1px solid #ddd;
            }
        """)
        self.table_frame.setObjectName("table_frame")
        
        # Table Widget
        self.tableWidget = QtWidgets.QTableWidget(self.table_frame)
        self.tableWidget.setGeometry(QtCore.QRect(20, 20, 1121, 511))
        font = QtGui.QFont()
        font.setPointSize(11)
        self.tableWidget.setFont(font)
        self.tableWidget.setStyleSheet("""
            QTableWidget {
                border: none;
                background-color: white;
                alternate-background-color: #f8f9fa;
                selection-background-color: #e3f2fd;
                selection-color: black;
                gridline-color: #e0e0e0;
            }
            QTableWidget::item {
                padding: 8px;
                border-bottom: 1px solid #eee;
            }
            QTableWidget::item:selected {
                background-color: #e3f2fd;
            }
            QHeaderView::section {
                background-color: #2c3e50;
                color: white;
                padding: 10px;
                border: none;
                font-weight: bold;
                font-size: 13px;
            }
            QTableWidget QScrollBar:vertical {
                width: 12px;
                background-color: #f5f5f5;
            }
            QTableWidget QScrollBar::handle:vertical {
                background-color: #bdc3c7;
                border-radius: 6px;
                min-height: 20px;
            }
            QTableWidget QScrollBar::handle:vertical:hover {
                background-color: #95a5a6;
            }
        """)
        self.tableWidget.setObjectName("tableWidget")
        self.tableWidget.setColumnCount(4)
        self.tableWidget.setRowCount(0)
        
        # Set horizontal header properties
        self.tableWidget.horizontalHeader().setDefaultAlignment(QtCore.Qt.AlignLeft)
        self.tableWidget.horizontalHeader().setStretchLastSection(True)
        self.tableWidget.verticalHeader().setVisible(False)
        self.tableWidget.setAlternatingRowColors(True)
        self.tableWidget.setSelectionBehavior(QtWidgets.QAbstractItemView.SelectRows)
        self.tableWidget.setEditTriggers(QtWidgets.QAbstractItemView.NoEditTriggers)
        
        item = QtWidgets.QTableWidgetItem()
        self.tableWidget.setHorizontalHeaderItem(0, item)
        item = QtWidgets.QTableWidgetItem()
        self.tableWidget.setHorizontalHeaderItem(1, item)
        item = QtWidgets.QTableWidgetItem()
        self.tableWidget.setHorizontalHeaderItem(2, item)
        item = QtWidgets.QTableWidgetItem()
        self.tableWidget.setHorizontalHeaderItem(3, item)
        
        # Set column widths
        self.tableWidget.setColumnWidth(0, 150)  # id_tarif
        self.tableWidget.setColumnWidth(1, 300)  # daya
        self.tableWidget.setColumnWidth(2, 300)  # tarif_perkwh (sebelumnya jenis_daya)
        
        # Footer Section
        self.footer_frame = QtWidgets.QFrame(self.centralwidget)
        self.footer_frame.setGeometry(QtCore.QRect(100, 780, 1161, 80))
        self.footer_frame.setStyleSheet("""
            QFrame {
                background-color: white;
                border-radius: 10px;
                border: 1px solid #ddd;
            }
        """)
        self.footer_frame.setObjectName("footer_frame")
        
        # Kembali Button
        self.BtnLogout = QtWidgets.QPushButton(self.footer_frame)
        self.BtnLogout.setGeometry(QtCore.QRect(1010, 15, 130, 50))
        font = QtGui.QFont()
        font.setPointSize(12)
        font.setBold(True)
        font.setWeight(75)
        self.BtnLogout.setFont(font)
        self.BtnLogout.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.BtnLogout.setStyleSheet("""
            QPushButton {
                border-radius: 8px;
                border: 2px solid #e74c3c;
                background-color: white;
                color: #e74c3c;
            }
            QPushButton:hover {
                background-color: #e74c3c;
                color: white;
            }
            QPushButton:pressed {
                background-color: #c0392b;
                border-color: #c0392b;
                color: white;
            }
        """)
        self.BtnLogout.setObjectName("BtnLogout")
        
        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QtWidgets.QMenuBar(MainWindow)
        self.menubar.setGeometry(QtCore.QRect(0, 0, 1363, 30))
        self.menubar.setStyleSheet("""
            QMenuBar {
                background-color: #2c3e50;
                color: white;
                font-weight: bold;
            }
            QMenuBar::item {
                padding: 5px 15px;
                background-color: transparent;
            }
            QMenuBar::item:selected {
                background-color: #34495e;
            }
        """)
        self.menubar.setObjectName("menubar")
        MainWindow.setMenuBar(self.menubar)
        
        self.statusbar = QtWidgets.QStatusBar(MainWindow)
        self.statusbar.setObjectName("statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)

        self.search_input.hide()
        self.BtnSearch.hide()

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        # --- UBAH 3: Judul Window ---
        MainWindow.setWindowTitle(_translate("MainWindow", "Kelola Tarif"))
        
        # --- UBAH 4: Teks Label Utama ---
        self.Registration_label.setText(_translate("MainWindow", "Kelola Tarif"))
        
        self.BtnSearch.setText(_translate("MainWindow", "Cari"))
        self.BtnTambah.setText(_translate("MainWindow", "Tambah"))
        self.BtnLogout.setText(_translate("MainWindow", "Kembali"))
        
        # --- UBAH 5: Header Tabel (Penting) ---
        item = self.tableWidget.horizontalHeaderItem(0)
        item.setText(_translate("MainWindow", "ID Tarif")) # Sebelumnya ID Daya
        
        item = self.tableWidget.horizontalHeaderItem(1)
        item.setText(_translate("MainWindow", "Daya")) # Tetap Daya
        
        item = self.tableWidget.horizontalHeaderItem(2)
        item.setText(_translate("MainWindow", "Tarif per kWh")) # Sebelumnya Jenis Daya
        
        item = self.tableWidget.horizontalHeaderItem(3)
        item.setText(_translate("MainWindow", "Aksi"))

if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    MainWindow = QtWidgets.QMainWindow()
    ui = Ui_MainWindow()
    ui.setupUi(MainWindow)
    MainWindow.show()
    sys.exit(app.exec_())