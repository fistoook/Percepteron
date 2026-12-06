import os

os.makedirs("logs", exist_ok=True)

with open("logs/logs.log", "a") as log_file:
    os.dup2(log_file.fileno(), 2)

from PySide6.QtWidgets import QApplication

from Pixie import Pixie
from Goey import Goey
from Macey import Macey
from Alan import Alan
from Goeir import Goeir

def main():
    pixie = Pixie()

    app = QApplication()
    goey = Goeir()

    alan = Alan()

    macey = Macey(goey, pixie, alan)

    macey.run()
    
    goey.show()
    app.exec()

if __name__ == "__main__":
    main()