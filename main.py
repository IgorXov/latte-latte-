
from PyQt6 import uic
from PyQt6.QtWidgets import QMainWindow, QApplication, QWidget, QVBoxLayout, QLabel, QPushButton, QCheckBox, \
    QHBoxLayout, QLineEdit, QTextEdit, QTableWidgetItem
from PyQt6.QtCore import Qt, pyqtSignal
import sys
import sqlite3


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        uic.loadUi("main.ui", self)
        self.info = self.search()
        self.tablecoffe.setRowCount(len(self.info))
        self.tablecoffe.setColumnCount(6)
        self.tablecoffe.setHorizontalHeaderLabels(
            ['Название', 'Степень прожарки', 'Состояние', 'описание вкуса', 'Цена', 'Объём'])
        for x in range(len(self.info)):
            for y in range(6):
                self.tablecoffe.setItem(x, y, QTableWidgetItem(str(self.info[x][y])))

    def get_connection(self):
        conn = sqlite3.connect('coffee.sqlite')
        return conn

    def search(self):
        conn = self.get_connection()
        cur = conn.cursor()
        information = cur.execute(
            'SELECT title, degree_of_roasting, condition, taste_description, sale, volume FROM coffee').fetchall()
        cur.close()
        return information


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())
