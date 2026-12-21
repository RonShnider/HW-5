from PySide6.QtWidgets import QApplication, QWidget, QLabel, QPushButton, QComboBox, QFileDialog
from PySide6.QtGui import QDesktopServices
from PySide6.QtCore import QUrl
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg
from matplotlib.figure import Figure



class GraphWindow(QWidget):

    def __init__(self, main_window=None):
        super().__init__()
        self.main_window = main_window
        self.setupUI()

    def setupUI(self):
        self.setWindowTitle("Heat Transfer - Graphs")
        self.setFixedSize(760, 440)

        self.figure = Figure(figsize=(5.4, 3.8), dpi=100)
        self.canvas = FigureCanvasQTAgg(self.figure)
        self.canvas.setParent(self)
        self.canvas.setGeometry(15, 15, 540, 380)
        self.ax = self.figure.add_subplot()


        self.choice_caption = QLabel("Body to plot", self)
        self.choice_caption.setGeometry(580, 20, 160, 24)

        self.body_choice = QComboBox(self)
        self.body_choice.setGeometry(580, 46, 160, 32)
        self.body_choice.addItems(["Body 1" , "Body 2"])

        self.draw_btn = QPushButton("Draw", self)
        self.draw_btn.setGeometry(580, 95, 160, 36)
        self.draw_btn.clicked.connect(self.draw_temperature)

        self.clear_btn = QPushButton("Clear", self)
        self.clear_btn.setGeometry(580, 141, 160, 36)
        self.clear_btn.clicked.connect(self.clear_plot)

        self.export_btn = QPushButton("Export to CSV", self)
        self.export_btn.setGeometry(580, 187, 160, 36)
        self.export_btn.clicked.connect(self.export_to_csv)

        self.note_label = QLabel("Run an experiment, then press Draw.", self)
        self.note_label.setObjectName("note_label")
        self.note_label.setGeometry(15, 400, 730, 30)

        self.clear_plot()

    def style_axes(self):
        self.figure.set_facecolor("#fdf6ec")
        self.ax.set_facecolor("white")
        self.ax.spines["top"].set_visible(False)
        self.ax.spines["right"].set_visible(False)
        self.ax.set_title("Temperature vs Time", fontweight="bold")
        self.ax.set_xlabel("Time (s)")
        self.ax.set_ylabel("Temperature (°C)")
        self.figure.tight_layout()

    def draw_temperature(self):
        if self.main_window is None or len(self.main_window.time_list) == 0:
            self.note_label.setText("No data yet, Run an experiment in the main window first ")
            return

        if self.body_choice.currentText() == "Body 1":
            self.ax.plot(self.main_window.time_list, self.main_window.body1_temperatures,
                         color="red", linewidth=2, label="Body 1")
        else:
            self.ax.plot(self.main_window.time_list, self.main_window.body2_temperatures,
                         color="blue", linewidth=2, label="Body 2")

        self.ax.legend(loc="upper right")
        self.style_axes()
        self.canvas.draw()
        self.note_label.setText(f"{self.body_choice.currentText()} added to the graph.")

    def clear_plot(self):
        self.ax.clear()
        self.style_axes()
        self.canvas.draw()
        self.note_label.setText("Graph cleared.")

    def export_to_csv(self):
        if self.main_window is None or len(self.main_window.time_list) == 0:
            self.note_label.setText("No data to export yet ")
            return

        filename, _ = QFileDialog.getSaveFileName(self, "Save experiment data" , "heat_experiment.csv" , "CSV files (*.csv)")
        if filename == "":
            return

        with open(filename, "w") as f:
            f.write("Time (s),Temperature 1 (C),Temperature 2 (C)\n")
            for i in range(len(self.main_window.time_list)):
                f.write(f"{self.main_window.time_list[i]:.2f},"
                        f"{self.main_window.body1_temperatures[i]:.4f},"
                        f"{self.main_window.body2_temperatures[i]:.4f}\n")

        
        QDesktopServices.openUrl(QUrl.fromLocalFile(filename))
        self.note_label.setText(f"Saved: {filename}")


if __name__ == "__main__":
    app = QApplication()
    with open("style.qss") as f:
        app.setStyleSheet(f.read())
    window = GraphWindow()
    window.show()
    app.exec()