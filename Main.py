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
        self.setFixedSize(700, 490)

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


        self.link_bar = QLabel(self)
        self.link_bar.setObjectName("link_bar")
        self.link_bar.setGeometry(215, 140, 270, 30)

        self.conductivity_caption = QLabel("Conductivity", self)
        self.conductivity_caption.setGeometry(280, 72, 140, 22)
        self.conductivity_caption.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.conductivity_box = QDoubleSpinBox(self)
        self.conductivity_box.setGeometry(280, 96, 140, 30)
        self.conductivity_box.setRange(0.1, 5.0)
        self.conductivity_box.setSingleStep(0.1)
        self.conductivity_box.setValue(1.0)
        self.conductivity_box.setSuffix(" J/s°C")

         
        self.body2_panel = QLabel(self)
        self.body2_panel.setGeometry(485, 70, 130, 170)

        self.body2_slider = QSlider(Qt.Orientation.Vertical, self)
        self.body2_slider.setGeometry(630, 70, 30, 170)
        self.body2_slider.setRange(0, 200)
        self.body2_slider.valueChanged.connect(self.right_temperature_changed)


        self.body1_temp_caption = QLabel("Temp.", self)
        self.body1_temp_caption.setGeometry(20, 262, 70, 30)
        self.body1_temp_box = QDoubleSpinBox(self)
        self.body1_temp_box.setGeometry(95, 262, 130, 30)
        self.body1_temp_box.setRange(0.0, 200.0)
        self.body1_temp_box.setSuffix(" °C")
        self.body1_temp_box.setReadOnly(True)
        self.body1_temp_box.setButtonSymbols(QDoubleSpinBox.ButtonSymbols.NoButtons)

        self.body1_mass_caption = QLabel("Mass", self)
        self.body1_mass_caption.setGeometry(20, 302, 70, 30)
        self.body1_mass_box = QDoubleSpinBox(self)
        self.body1_mass_box.setGeometry(95, 302, 130, 30)
        self.body1_mass_box.setRange(1.0, 1000.0)
        self.body1_mass_box.setValue(10.0)
        self.body1_mass_box.setSuffix(" kg")

        
        self.body1_cap_caption = QLabel("H. Cap.", self)
        self.body1_cap_caption.setGeometry(20, 342, 70, 30)
        self.body1_cap_box = QDoubleSpinBox(self)
        self.body1_cap_box.setGeometry(95, 342, 130, 30)
        self.body1_cap_box.setRange(0.1, 1000.0)
        self.body1_cap_box.setSingleStep(0.1)
        self.body1_cap_box.setValue(0.4)
        self.body1_cap_box.setSuffix(" J/kg°C")

        
        self.body2_temp_box = QDoubleSpinBox(self)
        self.body2_temp_box.setGeometry(475, 262, 130, 30)
        self.body2_temp_box.setRange(0.0, 200.0)
        self.body2_temp_box.setSuffix(" °C")
        self.body2_temp_box.setReadOnly(True)
        self.body2_temp_box.setButtonSymbols(QDoubleSpinBox.ButtonSymbols.NoButtons)
        self.body2_temp_caption = QLabel("Temp.", self)
        self.body2_temp_caption.setGeometry(615, 262, 70, 30)

        self.body2_mass_box = QDoubleSpinBox(self)
        self.body2_mass_box.setGeometry(475, 302, 130, 30)
        self.body2_mass_box.setRange(1.0, 1000.0)
        self.body2_mass_box.setValue(10.0)
        self.body2_mass_box.setSuffix(" kg")
        self.body2_mass_caption = QLabel("Mass", self)
        self.body2_mass_caption.setGeometry(615, 302, 70, 30)

        
        self.body2_cap_box = QDoubleSpinBox(self)
        self.body2_cap_box.setGeometry(475, 342, 130, 30)
        self.body2_cap_box.setRange(0.1, 1000.0)
        self.body2_cap_box.setSingleStep(0.1)
        self.body2_cap_box.setValue(0.4)
        self.body2_cap_box.setSuffix(" J/kg°C")
        self.body2_cap_caption = QLabel("H. Cap.", self)
        self.body2_cap_caption.setGeometry(615, 342, 70, 30)

        self.run_btn = QPushButton("Start", self)
        self.run_btn.setObjectName("run_btn")
        self.run_btn.setGeometry(290, 260, 120, 34)
        self.run_btn.setCheckable(True)
        self.run_btn.toggled.connect(self.start_stop_button_method)

        self.reset_btn = QPushButton("Reset", self)
        self.reset_btn.setObjectName("reset_btn")
        self.reset_btn.setGeometry(290, 300, 120, 34)
        self.reset_btn.clicked.connect(self.reset_all)

        self.graphs_btn = QPushButton("Graphs", self)
        self.graphs_btn.setGeometry(290, 340, 120, 34)
        self.graphs_btn.clicked.connect(self.open_graph_window)

        self.about_btn = QPushButton("About", self)
        self.about_btn.setGeometry(290, 380, 120, 34)
        self.about_btn.clicked.connect(self.open_about_window)

        self.clock_label = QLabel("Time: 0.00 s", self)
        self.clock_label.setObjectName("clock_label")
        self.clock_label.setGeometry(0, 435, 700, 30)
        self.clock_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.left_temperature_changed(0)
        self.right_temperature_changed(0)


    
    def left_temperature_changed(self, value):
        self.body1_temp_box.setValue(value)
        red = int(255 * value / 200)
        self.body1_panel.setStyleSheet(f"background-color: rgb({red}, 0, 0); border-radius: 8px;")

    
    def right_temperature_changed(self, value):
        self.body2_temp_box.setValue(value)
        red = int(255 * value / 200)
        self.body2_panel.setStyleSheet(f"background-color: rgb({red}, 0, 0); border-radius: 8px;")



    
    def start_stop_button_method(self, checked):
        if checked:
            self.run_btn.setText("Stop")
            self.body1 = Body(self.body1_mass_box.value(), self.body1_cap_box.value(),
                              self.body1_temp_box.value())
            self.body2 = Body(self.body2_mass_box.value(), self.body2_cap_box.value(),
                              self.body2_temp_box.value())
            self.set_inputs_enabled(False)

            self.counter = 0
            self.time_list = []
            self.body1_temperatures = []
            self.body2_temperatures = []
            self.timer.start(10)        
        else:
            self.timer.stop()
            self.run_btn.setText("Start")
            self.set_inputs_enabled(True)

    
    def timer_method(self):
        self.time_list.append(self.counter * self.dt)
        self.body1_temperatures.append(self.body1.temperature)
        self.body2_temperatures.append(self.body2.temperature)
        self.counter = self.counter + 1

        conductivity = self.conductivity_box.value()
        I1 = conductivity * (self.body2.temperature - self.body1.temperature)
        I2 = conductivity * (self.body1.temperature - self.body2.temperature)
        Q1 = I1 * self.dt
        Q2 = I2 * self.dt

        T1 = self.body1.add_heat(Q1)
        T2 = self.body2.add_heat(Q2)


        self.body1_slider.setValue(int(T1))
        self.body1_temp_box.setValue(T1)
        self.body2_slider.setValue(int(T2))
        self.body2_temp_box.setValue(T2)
        self.clock_label.setText(f"Time: {self.counter * self.dt:.2f} s")

        
        if abs(T1 - T2) < 0.01:
            self.run_btn.setChecked(False)
            self.clock_label.setText(f"Equal temperatures after {self.counter * self.dt:.2f} s")

    def reset_all(self):
        self.run_btn.setChecked(False)

        self.body1_slider.setValue(0)
        self.body2_slider.setValue(0)
        self.left_temperature_changed(0)
        self.right_temperature_changed(0)
        self.body1_mass_box.setValue(10.0)
        self.body2_mass_box.setValue(10.0)
        self.body1_cap_box.setValue(0.4)
        self.body2_cap_box.setValue(0.4)
        self.conductivity_box.setValue(1.0)

        self.body1 = None
        self.body2 = None
        self.counter = 0
        self.time_list = []
        self.body1_temperatures = []
        self.body2_temperatures = []
        self.clock_label.setText("Time: 0.00 s")
        self.graph_window.clear_plot()
    
    def set_inputs_enabled(self, enabled):
        self.body1_slider.setEnabled(enabled)
        self.body2_slider.setEnabled(enabled)
        self.body1_mass_box.setEnabled(enabled)
        self.body2_mass_box.setEnabled(enabled)
        self.body1_cap_box.setEnabled(enabled)
        self.body2_cap_box.setEnabled(enabled)
        self.conductivity_box.setEnabled(enabled)




    
    def open_graph_window(self):
        self.graph_window.show()

    def open_about_window(self):
        self.about_window.show()

    def closeEvent(self, event):
        self.timer.stop()
        self.graph_window.close()
        self.about_window.close()


if __name__ == "__main__":
    app = QApplication()
    with open("style.qss") as f:
        app.setStyleSheet(f.read())
    window = HeatTransfer()
    window.show()
    app.exec()