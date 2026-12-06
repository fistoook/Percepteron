from PySide6.QtWidgets import QApplication, QMainWindow, QWidget, QLabel, QHBoxLayout, QVBoxLayout, QPushButton, QComboBox, QGridLayout
from PySide6.QtGui import QPixmap

class Goeir(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Land & Sea Classifier")
        self.resize(900, 600)

        self.name = "goeir"

    def get_name(self):
        return self.name

    def start(self, callback=None):
        pass

    def update_widgets(self, images, predictions, classifications):
        pass