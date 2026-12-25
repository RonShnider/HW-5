from PySide6.QtWidgets import QApplication, QWidget, QLabel, QPushButton, QSlider, QDoubleSpinBox
from PySide6.QtCore import Qt, QTimer
from Body import Body
from GraphWindow import GraphWindow
from About import AboutWindow




class HeatTransfer(QWidget):

    def __init__(self):
        super().__init__()
        self.graph_window = GraphWindow(self)
        self.about_window = AboutWindow()
