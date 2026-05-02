import sys
from PyQt6.QtWidgets import QApplication
from controller import Controller


app = QApplication(sys.argv)
window = Controller()
window.show()
app.exec()