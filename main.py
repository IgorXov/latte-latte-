from PyQt6 import uic
from PyQt6.QtWidgets import QMainWindow, QApplication, QWidget, QVBoxLayout, QLabel, QPushButton, QCheckBox, \
    QHBoxLayout, QLineEdit, QTextEdit, QTableWidgetItem, QDialog
from PyQt6.QtCore import Qt, pyqtSignal
import sys
import sqlite3


class AddEditForm(QDialog):
    def __init__(self, coffee_id=None):
        super().__init__()
        uic.loadUi("ui/addEditCoffeeForm.ui", self)
        self.coffee_id = coffee_id
        self.saveButton.clicked.connect(self.save_coffee)
        self.cancelButton.clicked.connect(self.reject)

        if coffee_id:
            self.load_coffee_data()

    def load_coffee_data(self):
        conn = sqlite3.connect('data/coffee.sqlite')
        cur = conn.cursor()
        coffee_data = cur.execute('SELECT * FROM coffee WHERE id = ?', (self.coffee_id,)).fetchone()
        cur.close()
        conn.close()

        if coffee_data:
            self.titleEdit.setText(str(coffee_data[1]))
            self.roastEdit.setText(str(coffee_data[2]))
            self.conditionEdit.setText(str(coffee_data[3]))
            self.tasteEdit.setText(str(coffee_data[4]))
            self.priceEdit.setText(str(coffee_data[5]))
            self.volumeEdit.setText(str(coffee_data[6]))

    def save_coffee(self):
        title = self.titleEdit.text()
        roast = self.roastEdit.text()
        condition = self.conditionEdit.text()
        taste = self.tasteEdit.text()
        price = self.priceEdit.text()
        volume = self.volumeEdit.text()

        conn = sqlite3.connect('data/coffee.sqlite')
        cur = conn.cursor()

        if self.coffee_id:
            cur.execute('''UPDATE coffee 
                           SET title = ?, degree_of_roasting = ?, condition = ?, 
                           taste_description = ?, sale = ?, volume = ? 
                           WHERE id = ?''',
                        (title, roast, condition, taste, price, volume, self.coffee_id))
        else:
            cur.execute('''INSERT INTO coffee 
                           (title, degree_of_roasting, condition, taste_description, sale, volume) 
                           VALUES (?, ?, ?, ?, ?, ?)''',
                        (title, roast, condition, taste, price, volume))

        conn.commit()
        cur.close()
        conn.close()
        self.accept()


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi("ui/main.ui", self)
        self.load_data()
        self.addButton.clicked.connect(self.add_coffee)
        self.editButton.clicked.connect(self.edit_coffee)

    def get_connection(self):
        conn = sqlite3.connect('data/coffee.sqlite')
        return conn

    def load_data(self):
        conn = self.get_connection()
        cur = conn.cursor()
        information = cur.execute(
            'SELECT title, degree_of_roasting, condition, taste_description, sale, volume FROM coffee').fetchall()
        cur.close()
        conn.close()

        self.tablecoffe.setRowCount(len(information))
        self.tablecoffe.setColumnCount(6)
        self.tablecoffe.setHorizontalHeaderLabels(
            ['Название', 'Степень прожарки', 'Состояние', 'описание вкуса', 'Цена', 'Объём'])
        for x in range(len(information)):
            for y in range(6):
                self.tablecoffe.setItem(x, y, QTableWidgetItem(str(information[x][y])))

    def get_selected_coffee_id(self):
        selected_row = self.tablecoffe.currentRow()
        if selected_row >= 0:
            coffee_name = self.tablecoffe.item(selected_row, 0).text()
            conn = self.get_connection()
            cur = conn.cursor()
            coffee_id = cur.execute('SELECT id FROM coffee WHERE title = ?', (coffee_name,)).fetchone()[0]
            cur.close()
            conn.close()
            return coffee_id
        return None

    def add_coffee(self):
        form = AddEditForm()
        if form.exec():
            self.load_data()

    def edit_coffee(self):
        coffee_id = self.get_selected_coffee_id()
        if coffee_id:
            form = AddEditForm(coffee_id)
            if form.exec():
                self.load_data()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())