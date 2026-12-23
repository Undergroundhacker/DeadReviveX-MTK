from PyQt5.QtWidgets import *
from PyQt5.QtCore import *
from PyQt5.QtGui import *

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("DeadReviveX-MTK 🔥")
        self.setFixedSize(400, 300)
        self.setStyleSheet("background: #121212; color: #00ff00; font-family: Consolas;")

        layout = QVBoxLayout()
        title = QLabel("DeadReviveX-MTK")
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("font-size: 24px; font-weight: bold; color: #ff0000;")

        btn = QPushButton("Revive Phone 🔓")
        btn.setStyleSheet("background: #333; color: white; padding: 15px; font-size: 16px; border: 2px solid red;")
        btn.clicked.connect(self.start_revive)

        layout.addWidget(title)
        layout.addWidget(btn)

        container = QWidget()
        container.setLayout(layout)
        self.setCentralWidget(container)

    def start_revive(self):
        from main import revive_phone
        revive_phone()

# Run it
if __name__ == "__main__":
    import sys
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())
