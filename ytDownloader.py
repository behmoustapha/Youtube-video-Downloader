import sys
from pathlib import Path
from PyQt6.QtCore import pyqtSlot
from PyQt6.QtWidgets import QApplication, QWidget, QPushButton, QLabel, QVBoxLayout, QLineEdit, QFileDialog, QComboBox
from yt_dlp import YoutubeDL


class win(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Youtube video downloader")
        self.setMinimumSize(400, 300)
        self.link = QLineEdit()
        self.link.setPlaceholderText("Collez l'URL de la vidéo ici")
        self.button = QPushButton("Telécharger")
        self.menu = QComboBox()
        self.menu.addItems(["mp4","mp3","wav"])

        layout = QVBoxLayout()
        layout.addWidget(self.link)
        layout.addWidget(self.menu)
        layout.addWidget(self.button)

        self.setLayout(layout)
        self.button.clicked.connect(self.download)
    
    @pyqtSlot()
    def download(self):
        l = self.link.text()
        url = f"{l}"
        self.out = QFileDialog.getExistingDirectory(self)
        fileType = self.menu.currentText()

        options = {
            "format": "bv*+ba/b",
            "format_sort": ["res", "vcodec:h264", "acodec:aac"],
            "merge_output_format": f"{fileType}",
            "outtmpl": f"{self.out}/%(title)s.%(ext)s",
            "noplaylist": True,
        }

        with YoutubeDL(options) as ydl:
            ydl.download([url])


app = QApplication(sys.argv)
window = win()
window.show()
sys.exit(app.exec())