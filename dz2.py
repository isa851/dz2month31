import sys
from PyQt6.QtWidgets import QApplication, QWidget, QPushButton, QMessageBox, QVBoxLayout


class MainWindow(QWidget):  
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Моё первое PyQt6 приложение")

        self.button = QPushButton("Нажми меня")
        self.button.clicked.connect(self.on_button_click)
        layout = QVBoxLayout()
        layout.addWidget(self.button)
        self.setLayout(layout)


    def on_button_click(self):
        msg = QMessageBox()
        msg.setWindowTitle("Сообщение")
        msg.setText("Ты нажал кнопку!")
        msg.exec()

