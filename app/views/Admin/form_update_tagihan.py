# -*- coding: utf-8 -*-

from PyQt5 import QtCore, QtGui, QtWidgets
from PyQt5.QtWidgets import QDialog, QVBoxLayout


class Ui_FormUpdateTagihanDialog(object):
    """UI yang sudah dikonversi untuk QDialog"""
    
    def setupUi(self, Dialog):
        Dialog.setObjectName("Dialog")
        Dialog.resize(707, 898)
        Dialog.setStyleSheet("background-color: rgb(255, 255, 255);")
        
        # Widget utama
        self.widget = QtWidgets.QWidget(Dialog)
        self.widget.setGeometry(QtCore.QRect(0, 0, 707, 898))
        self.widget.setObjectName("widget")
        
        # Elemen UI (copy dari form_update_tagihan.py tapi tanpa MainWindow)
        self.InUsername_2 = QtWidgets.QLineEdit(self.widget)
        self.InUsername_2.setGeometry(QtCore.QRect(80, 220, 561, 65))
        font = QtGui.QFont()
        font.setPointSize(12)
        self.InUsername_2.setFont(font)
        self.InUsername_2.setStyleSheet("padding:20px 20px;\n"
"border-radius:25px;\n"
"color: rgb(36, 31, 49);\n"
"border: 1px solid rgb(119, 118, 123);")
        self.InUsername_2.setText("")
        self.InUsername_2.setClearButtonEnabled(True)
        self.InUsername_2.setObjectName("InUsername_2")
        
        self.BtnSubmit = QtWidgets.QPushButton(self.widget)
        self.BtnSubmit.setGeometry(QtCore.QRect(70, 690, 571, 63))
        self.BtnSubmit.setMinimumSize(QtCore.QSize(0, 63))
        font = QtGui.QFont()
        font.setPointSize(12)
        font.setBold(True)
        font.setWeight(75)
        self.BtnSubmit.setFont(font)
        self.BtnSubmit.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.BtnSubmit.setStyleSheet("border-radius:20px;\n"
"background-color: rgb(53, 132, 228);\n"
"color: rgb(255, 255, 255);")
        self.BtnSubmit.setObjectName("BtnSubmit")
        
        self.PickRole = QtWidgets.QComboBox(self.widget)
        self.PickRole.setGeometry(QtCore.QRect(80, 330, 561, 63))
        self.PickRole.setMinimumSize(QtCore.QSize(60, 60))
        self.PickRole.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.PickRole.setAcceptDrops(False)
        self.PickRole.setLayoutDirection(QtCore.Qt.LeftToRight)
        self.PickRole.setStyleSheet("border-radius:20px;\n"
"padding:20px 20px;\n"
"border: 1px solid rgb(119, 118, 123);\n"
"color: rgb(36, 31, 49);")
        self.PickRole.setObjectName("PickRole")
        
        self.Registration_label = QtWidgets.QLabel(self.widget)
        self.Registration_label.setGeometry(QtCore.QRect(0, 20, 721, 61))
        font = QtGui.QFont()
        font.setPointSize(25)
        font.setBold(True)
        font.setWeight(75)
        font.setStrikeOut(False)
        self.Registration_label.setFont(font)
        self.Registration_label.setMouseTracking(True)
        self.Registration_label.setAlignment(QtCore.Qt.AlignCenter)
        self.Registration_label.setObjectName("Registration_label")
        
        self.PickRole_2 = QtWidgets.QComboBox(self.widget)
        self.PickRole_2.setGeometry(QtCore.QRect(80, 440, 561, 63))
        self.PickRole_2.setMinimumSize(QtCore.QSize(60, 60))
        self.PickRole_2.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.PickRole_2.setAcceptDrops(False)
        self.PickRole_2.setLayoutDirection(QtCore.Qt.LeftToRight)
        self.PickRole_2.setStyleSheet("border-radius:20px;\n"
"padding:20px 20px;\n"
"border: 1px solid rgb(119, 118, 123);\n"
"color: rgb(36, 31, 49);")
        self.PickRole_2.setObjectName("PickRole_2")
        
        self.InUsername = QtWidgets.QLineEdit(self.widget)
        self.InUsername.setGeometry(QtCore.QRect(80, 110, 561, 65))
        font = QtGui.QFont()
        font.setPointSize(12)
        self.InUsername.setFont(font)
        self.InUsername.setStyleSheet("padding:20px 20px;\n"
"border-radius:25px;\n"
"color: rgb(36, 31, 49);\n"
"border: 1px solid rgb(119, 118, 123);")
        self.InUsername.setText("")
        self.InUsername.setClearButtonEnabled(True)
        self.InUsername.setObjectName("InUsername")
        
        self.BtnBack = QtWidgets.QPushButton(self.widget)
        self.BtnBack.setGeometry(QtCore.QRect(70, 770, 571, 63))
        self.BtnBack.setMinimumSize(QtCore.QSize(0, 63))
        font = QtGui.QFont()
        font.setPointSize(12)
        font.setBold(True)
        font.setWeight(75)
        self.BtnBack.setFont(font)
        self.BtnBack.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.BtnBack.setStyleSheet("border:1px solid rgb(53, 132, 228);\n"
"border-radius:20px;\n"
"color: rgb(53, 132, 228);")
        self.BtnBack.setObjectName("BtnBack")

        self.retranslateUi(Dialog)
        QtCore.QMetaObject.connectSlotsByName(Dialog)

    def retranslateUi(self, Dialog):
        _translate = QtCore.QCoreApplication.translate
        Dialog.setWindowTitle(_translate("Dialog", "Update Tagihan"))
        self.InUsername_2.setPlaceholderText(_translate("Dialog", "Masukkan Kwh terakhir ..."))
        self.BtnSubmit.setText(_translate("Dialog", "Update"))
        self.PickRole.setProperty("placeholderText", _translate("Dialog", "Pilih Tahun"))
        self.Registration_label.setText(_translate("Dialog", "Update Tagihan"))
        self.PickRole_2.setProperty("placeholderText", _translate("Dialog", "Pilh Bulan"))
        self.InUsername.setPlaceholderText(_translate("Dialog", "Masukkan username..."))
        self.BtnBack.setText(_translate("Dialog", "Back"))


class FormUpdateTagihanDialog(QDialog):
    """Dialog untuk update tagihan"""
    
    def __init__(self, bulan=None, tahun=None, parent=None):
        super().__init__(parent)
        self.ui = Ui_FormUpdateTagihanDialog()
        self.ui.setupUi(self)
        
        # Setup comboboxes
        self.setup_comboboxes(bulan, tahun)
        
        # Hide unnecessary fields
        self.ui.InUsername.setVisible(False)
        self.ui.InUsername_2.setVisible(False)
        
        # Connect buttons
        self.ui.BtnBack.clicked.connect(self.reject)
        self.ui.BtnSubmit.clicked.connect(self.accept)
    
    def setup_comboboxes(self, bulan=None, tahun=None):
        """Setup combobox values"""
        # Tahun
        self.ui.PickRole.clear()
        self.ui.PickRole.addItem("Pilih Tahun")
        for year in range(2020, 2031):
            self.ui.PickRole.addItem(str(year))
        
        # Bulan
        self.ui.PickRole_2.clear()
        self.ui.PickRole_2.addItem("Pilih Bulan")
        for month in range(1, 13):
            self.ui.PickRole_2.addItem(str(month))
        
        # Set current values
        if tahun:
            index = self.ui.PickRole.findText(str(tahun))
            if index >= 0:
                self.ui.PickRole.setCurrentIndex(index)
        
        if bulan:
            index = self.ui.PickRole_2.findText(str(bulan))
            if index >= 0:
                self.ui.PickRole_2.setCurrentIndex(index)
    
    def get_data(self):
        """Get data dari form"""
        return {
            'bulan': self.ui.PickRole_2.currentText(),
            'tahun': self.ui.PickRole.currentText()
        }