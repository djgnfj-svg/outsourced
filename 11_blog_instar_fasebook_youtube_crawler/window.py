'''
pyside6-uic 11base.ui -o ui.py
'''

'''
TODO :
1. URL 입력 여부 판단이후 로그에 출력하기
'''

# import debugpy
from PySide6.QtCore import QRunnable, QThreadPool, QObject, Signal
from PySide6.QtWidgets import QApplication, QMainWindow

from ui import Ui_MainWindow


class WorkerSignals(QObject):
    finished = Signal(list)

class SearchTask(QRunnable):
    def __init__(self, main_window):
        super().__init__()
        self.main_window = main_window
        self.signals = WorkerSignals()

    def run(self):
        pass

class MainWindow(QMainWindow, Ui_MainWindow):
    def __init__(self, *args, **kwargs):
        super(MainWindow, self).__init__(*args, **kwargs)
        self.setupUi(self)
        self.thread_pool = QThreadPool()
        self.is_finished = False
        self._init_ui()

    def _init_ui(self):
        # 처음 초기화
        self.url_textedit.setPlaceholderText("URL을 입력하세요.")
        self.url_textedit.setEnabled(False)
        self.url_btn.setEnabled(False)
        self.log_tabelview.setEnabled(False)
        self.log_textedit.setEnabled(False)
        self.excel_save_btn.setEnabled(False)
        self.filename_label.setEnabled(False)
        self.file_textedit.setEnabled(False)

        self.target_combox.currentIndexChanged.connect(self._set_tableview)

    def _set_tableview(self):
        print(self.target_combox)
        # combox에서 선택한 값에 따라서 tableview를 세팅
        if self.target_combox.currentText() == "Instagram":
            print("Instagram")


    def _set_log_message(self, text, color):
        # 로그 라벨 세팅
        if color == "red":
            # style sheet을 이용하여 폰트 사이즈와 색상을 변경
            self.log_textedit.setStyleSheet("font-size: 20px; color: red;")
        elif color == "blue":
            self.log_textedit.setStyleSheet("font-size: 20px; color: blue;")
        elif color == "green":
            self.log_textedit.setStyleSheet("font-size: 20px; color: green;")
        self.log_textedit.append(text)
        self.log_textedit.append("\n")

    def update_ui(self, result):
        if self.is_finished:
            pass
        return []

    def _set_driver_init(self):
        pass

    def start_search(self):
        self.search_task = SearchTask(self)
        # connect는 search_task가 끝나면 update_ui를 실행하라는 의미
        self.search_task.signals.finished.connect(self.update_ui)
        self.thread_pool.start(self.search_task)

    def perform_search(self):        
        return []