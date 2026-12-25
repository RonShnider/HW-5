from PySide6.QtWidgets import QWidget, QLabel
from PySide6.QtGui import QPixmap

class AboutWindow(QWidget):

    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        self.setWindowTitle("About")
        self.setGeometry(550, 100, 320, 420)
        self.setStyleSheet("background-color: #f0f4ff;")

        title_label = QLabel("About Me", self)
        title_label.setGeometry(100, 15, 280, 40)
        title_label.setStyleSheet("font-size: 24px; font-weight: bold; color: darkblue;")

        self.photo_label = QLabel(self)
        self.photo_label.setGeometry(60, 65, 200, 200)
        self.photo_label.setStyleSheet("border: 2px solid darkblue;")
        photo = QPixmap("my_photo.jpeg")
        photo = photo.scaled(200, 200)
        self.photo_label.setPixmap(photo)

        name_label = QLabel("Name: Ron Shnider", self)
        name_label.setGeometry(20, 285, 280, 30)
        name_label.setStyleSheet("font-size: 16px; font-weight: bold;")

        email_label = QLabel("Email: ron.shnider@s.afeka.ac.il", self)
        email_label.setGeometry(20, 320, 280, 30)
        email_label.setStyleSheet("font-size: 14px;")

        linkedin_label = QLabel('<a href="https://www.youtube.com/watch?v=dQw4w9WgXcQ&list=RDdQw4w9WgXcQ&start_radio=1">My LinkedIn page</a>', self)
        linkedin_label.setGeometry(20, 355, 280, 30)
        linkedin_label.setStyleSheet("font-size: 14px;")
        linkedin_label.setOpenExternalLinks(True)
        github_label = QLabel('<a href="https://github.com/RonShnider/HW5">Code on GitHub</a>', self)
        github_label.setGeometry(20, 385, 280, 30)
        github_label.setStyleSheet("font-size: 14px;")
        github_label.setOpenExternalLinks(True)