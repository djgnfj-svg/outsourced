import sys
from PySide6.QtWidgets import QApplication, QPushButton, QVBoxLayout, QWidget
from PySide6.QtCore import QUrl
from PySide6.QtWebEngineWidgets import QWebEngineView

class BrowserWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        self.setWindowTitle('Web Browser Example')
        self.setGeometry(300, 300, 800, 600)

        self.webView = QWebEngineView()
        self.button = QPushButton('Go to Naver')
        self.button.clicked.connect(self.open_naver)

        layout = QVBoxLayout()
        layout.addWidget(self.button)
        layout.addWidget(self.webView)

        self.setLayout(layout)

    def open_naver(self):
        self.webView.setUrl(QUrl("http://naver.com"))

def main():
    app = QApplication(sys.argv)
    window = BrowserWindow()
    window.show()
    sys.exit(app.exec_())

if __name__ == '__main__':
    main()

