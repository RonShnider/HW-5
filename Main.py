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

        
        self.body1 = None
        self.body2 = None
        self.dt = 0.01
        self.counter = 0
        self.time_list = []
        self.body1_temperatures = []
        self.body2_temperatures = []

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.timer_method)

        self.setupUI()

    
    def setupUI(self):
        self.setWindowTitle("Heat Transfer Simulator")
        self.setFixedSize(700, 450)

        self.title_label = QLabel("Heat Conduction Between Two Bodies", self)
        self.title_label.setObjectName("main_title")
        self.title_label.setGeometry(0, 12, 700, 36)
        self.title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.body1_slider = QSlider(Qt.Orientation.Vertical, self)
        self.body1_slider.setGeometry(40, 70, 30, 170)
        self.body1_slider.setRange(0, 200)
        self.body1_slider.valueChanged.connect(self.left_temperature_changed)

        self.body1_panel = QLabel(self)
        self.body1_panel.setGeometry(85, 70, 130, 170)