import requests
import debugpy

from datetime import datetime

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from PySide6.QtWidgets import QApplication, QMainWindow
from PySide6.QtCore import QDate, QRunnable, QThreadPool, QObject, Signal

from ui import Ui_MainWindow
from functions import main_search

class WorkerSignals(QObject):
    finished = Signal(list)

class SaveTask(QRunnable):
    def __init__(self, main_window):
        super().__init__()
        self.main_window = main_window
        self.signals = WorkerSignals()

    def run(self):
        pass

class SearchTask(QRunnable):
    def __init__(self, main_window):
        super().__init__()
        self.main_window = main_window
        self.signals = WorkerSignals()
        self.is_stopped = False

    def run(self):
        # debugpy.debug_this_thread()
        main_search(self.main_window)

class MainWindow(QMainWindow, Ui_MainWindow):
    def __init__(self, *args, obj=None, **kwargs):
        super(MainWindow, self).__init__(*args, **kwargs)
        self.setupUi(self)

        self.date_input.setDate(QDate.currentDate())
        self.gallery_btn.clicked.connect(self.gallery_search)
        self.date_btn.clicked.connect(self.start_search_task)
        
        self.thread_pool = QThreadPool()
        self.is_finished = False
        
        self._set_ui()
    
    def _set_ui(self):
        # 버튼 비활성화
        self.save_btn.setEnabled(False)
        self.date_btn.setEnabled(False)
        self.date_input.setEnabled(False)
        
        #라디오 버튼 비활성화
        self.word_Radiobtn.setEnabled(False)
        self.comment_Radiobtn.setEnabled(False)
        
    def gallery_search(self):
        if self.gallery_input.text() == '':  # 갤러리 이름이 입력되지 않았을 경우
            self.log_browser.append('갤러리 이름이 입력되지 않았습니다.')
            return
        
        gallery_name = self.gallery_input.text()
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
        }

        if self.maingallery_Radiobtn.isChecked():
            response = requests.get(f'https://gall.dcinside.com/board/lists/?id={gallery_name}', headers=headers)
            if response.apparent_encoding == 'ascii':
                self.log_browser.append('해당 갤러리는 마이너 갤러리 입니다. 다시검색해 주세요')
                return
        elif self.minorgallery_Radiobtn.isChecked():
            response = requests.get(f'https://gall.dcinside.com/mgallery/board/lists/?id={gallery_name}', headers=headers)
            if response.apparent_encoding == 'ascii':
                self.log_browser.append('해당 갤러리는 메인 갤러리 입니다. 다시검색해 주세요')
                return
        elif self.minigallery_Radiobtn.isChecked():
            response = requests.get(f'https://gall.dcinside.com/mini/board/lists/?id={gallery_name}', headers=headers)

        if response.status_code == 200:
            self.current_url = response.url
            self.log_browser.append('해당 갤러리는 존재합니다.')
            self.date_btn.setEnabled(True)
            self.date_input.setEnabled(True)
            self.word_Radiobtn.setEnabled(True)
            self.comment_Radiobtn.setEnabled(True)
        elif response.status_code == 404:
            self.log_browser.append('해당 갤러리는 존재하지 않습니다.')
    
        return

    def on_search_finished(self, result):
        self.log_browser.append("끝났습니다.")
        pass

    def start_search_task(self):
        search_task = SearchTask(self)
        search_task.signals.finished.connect(self.on_search_finished)
        self.thread_pool.start(search_task)


    def on_save_finished(self):
        self.log_browser.append("저장이 끝났습니다.")
        pass

    def start_save_task(self):
        save_task = SaveTask(self)
        save_task.signals.finished.connect(self.on_search_finished)
        self.thread_pool.start(save_task)

if __name__ == '__main__':
    app = QApplication()
    window = MainWindow()
    window.show()
    app.exec()