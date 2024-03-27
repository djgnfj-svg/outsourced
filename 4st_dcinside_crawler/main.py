import requests
import debugpy

from datetime import datetime

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from PySide6.QtWidgets import QApplication, QMainWindow, QHeaderView
from PySide6.QtCore import QDate, QRunnable, QThreadPool, QObject, Signal

from ui import Ui_MainWindow
from functions import csv_save, main_search

class WorkerSignals(QObject):
    finished = Signal(list)

class SaveTask(QRunnable):
    def __init__(self, _result, _log, _column_num):
        super().__init__()
        self.signals = WorkerSignals()
        self.result = _result
        self.log = _log
        self.column_num = _column_num

    def run(self):
        csv_save(self.result, self.log, self.column_num)
        self.signals.finished.emit([])
    
class SearchTask(QRunnable):
    def __init__(self, main_window, log_func, view_table):
        super().__init__()
        self.main_window = main_window
        self.signals = WorkerSignals()
        self.is_stopped = False
        self.log_func = log_func
        self.view_table = view_table

    def run(self):
        # debugpy.debug_this_thread()
        result = main_search(self.main_window, self.log_func, self.view_table)
        self.signals.finished.emit(result)

class MainWindow(QMainWindow, Ui_MainWindow):
    def __init__(self, *args, obj=None, **kwargs):
        super(MainWindow, self).__init__(*args, **kwargs)
        self.setupUi(self)

        self.date_input.setDate(QDate.currentDate())
        self.gallery_btn.clicked.connect(self.gallery_search)
        self.date_btn.clicked.connect(self.start_search_task)
        self.save_btn.clicked.connect(self.start_save_task)
        
        self.thread_pool = QThreadPool()
        self.is_finished = False
        self.result = []
        
        self._set_ui()
    
    def _set_ui(self):
        # 버튼 비활성화
        self.save_btn.setEnabled(False)
        self.date_btn.setEnabled(False)
        self.date_input.setEnabled(False)

        #라디오 버튼 비활성화
        self.word_Radiobtn.setEnabled(False)
        self.comment_Radiobtn.setEnabled(False)
        
    def _set_log_label(self, text, color):
        if self.log_label.text():
            self.log_label.clear()
        
        if color == "red":
            self.log_label.setStyleSheet("font-size: 20px; color: red;")
        elif color == "blue":
            self.log_label.setStyleSheet("font-size: 20px; color: blue;")
        
        self.log_label.setText(text)

    def _set_refresh(self):
        pass
    
    def _set_searching(self):
        self.comment_Radiobtn.setEnabled(False)
        self.word_Radiobtn.setEnabled(False)
        if self.comment_Radiobtn.isChecked():
            self.view_table.setColumnCount(5)
            self.view_table.setHorizontalHeaderLabels(['POST 번호', '댓글내용', '댓글 작성자','댓글 작성자IP', 'POST 작성시간'])
        elif self.word_Radiobtn.isChecked():
            self.view_table.setColumnCount(4)
            self.view_table.setHorizontalHeaderLabels(['내용', '작성자ID', '작성자IP', '작성일'])

        # 모든 열이 사용 가능한 공간을 균등하게 나누도록 설정
        self.view_table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
    
    def _set_finish(self):
        pass

    def gallery_search(self):
        if self.gallery_input.text() == '':  # 갤러리 이름이 입력되지 않았을 경우
            self._set_log_label('갤러리 이름이 입력되지 않았습니다.', 'red')
            return
        
        gallery_name = self.gallery_input.text()
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
        }

        if self.maingallery_Radiobtn.isChecked():
            response = requests.get(f'https://gall.dcinside.com/board/lists/?id={gallery_name}', headers=headers)
            if response.apparent_encoding == 'ascii':
                self._set_log_label('해당 갤러리는 마이너 갤러리 입니다. 다시검색해 주세요', 'red')
                return
        elif self.minorgallery_Radiobtn.isChecked():
            response = requests.get(f'https://gall.dcinside.com/mgallery/board/lists/?id={gallery_name}', headers=headers)
            if response.apparent_encoding == 'ascii':
                self._set_log_label('해당 갤러리는 메인 갤러리 입니다. 다시검색해 주세요', 'red')
                return
        elif self.minigallery_Radiobtn.isChecked():
            response = requests.get(f'https://gall.dcinside.com/mini/board/lists/?id={gallery_name}', headers=headers)

        if response.status_code == 200:
            self.current_url = response.url
            self._set_log_label(f'{gallery_name} 갤러리를 찾았습니다.', 'blue')
            self.date_btn.setEnabled(True)
            self.date_input.setEnabled(True)
            self.word_Radiobtn.setEnabled(True)
            self.comment_Radiobtn.setEnabled(True)
        elif response.status_code == 404:
            self._set_log_label('갤러리를 찾을 수 없습니다.', 'red')
    
        return


    def on_search_finished(self, result):
        if result == []:
            self._set_log_label('해당 날짜에 검색결과가 없습니다.', 'red')
            # TODO : 재시도 로직 활성화
        else:
            self.result = result
            self._set_log_label(f'총 {len(result)}만큼 검색되었습니다. 잠시만 기다려주세요.', 'blue')
            
            self.is_finished = True
            self.save_btn.setEnabled(True)
            self.date_btn.setEnabled(False)
            self.date_input.setEnabled(False)
            self._set_log_label(f'총 {len(result)}만큼 검색되었습니다. 저장가능합니다.', 'blue')

    def start_search_task(self):
        self._set_searching()
        self.date_btn.setEnabled(False)
        self.date_input.setEnabled(False)
        self._set_log_label('검색을 시작합니다.', 'blue')
        # TODO : 만약에 finish가 됬는데 시도하면 물어는 보자
        search_task = SearchTask(self, self._set_log_label, self.view_table)
        search_task.signals.finished.connect(self.on_search_finished)
        self.thread_pool.start(search_task)


    def on_save_finished(self, result):
        self._set_log_label('저장이 완료되었습니다.', 'blue')
        self.save_btn.setEnabled(False)

    def start_save_task(self):
        self._set_log_label('저장중 입니다..', 'blue')
        save_task = SaveTask(self.result, self.log_label, self.view_table.columnCount())
        save_task.signals.finished.connect(self.on_save_finished)
        self.thread_pool.start(save_task)

if __name__ == '__main__':
    app = QApplication()
    window = MainWindow()
    window.show()
    app.exec()