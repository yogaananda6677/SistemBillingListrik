# app/main.py

import sys, os
from PyQt5.QtWidgets import QApplication
from app.controllers.HomePageController import HomePageController

if __name__ == "__main__":
    app = QApplication(sys.argv)

    home = HomePageController()
    home.start()

    sys.exit(app.exec_())
