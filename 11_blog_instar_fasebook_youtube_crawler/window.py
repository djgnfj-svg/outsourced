'''
pyside6-uic 11base.ui -o ui.py
'''

'''
TODO :
1. URL 입력 여부 판단이후 로그에 출력하기
'''

# import debugpy
from PySide6.QtCore import QThreadPool
from PySide6.QtWidgets import QMainWindow
from task import SaveTask, SearchTask

from ui import Ui_MainWindow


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
        self.log_tableview.setEnabled(False)
        self.log_textedit.setEnabled(False)
        # self.excel_save_btn.setEnabled(False)
        # self.filename_label.setEnabled(False)
        # self.file_textedit.setEnabled(False)
        
        self.excel_save_btn.setEnabled(True)
        self.filename_label.setEnabled(True)
        self.file_textedit.setEnabled(True)

        self.target_combox.currentIndexChanged.connect(self._update_tableview)
        self.url_btn.clicked.connect(self.start_search)
        self.excel_save_btn.clicked.connect(self.start_save)

    def _update_tableview(self):
        # 0기본 1인스타 2페북 3블로그 4유튜브
        index = self.target_combox.currentIndex()
        self.url_textedit.clear()
        if index == 0:
            self.log_tableview.setHorizontalHeaderLabels([])
            self._init_ui()
            return
        self._set_log_tableview(index)

    def _set_log_tableview(self, index):
        self.log_tableview.setEnabled(True)
        self.url_textedit.setEnabled(True)
        self.url_btn.setEnabled(True)
        self.log_tableview.setColumnWidth(0, 10)
        if index == 1:
            self.log_tableview.setColumnCount(6)
            self.log_tableview.setHorizontalHeaderLabels(["번호", "업로드 날짜", "콘텐츠 유형", "내용", "좋아요수", "URL"])
        elif index == 2:
            self.log_tableview.setColumnCount(7)
            self.log_tableview.setHorizontalHeaderLabels(["번호", "업로드 날짜", "콘텐츠 유형", "내용", "좋아요수", "댓글수", "URL"])

        elif index == 3:
            self.log_tableview.setColumnCount(7)
            self.log_tableview.setHorizontalHeaderLabels(["번호", "업로드 날짜", "제목", "내용", "공감수", "댓글수", "URL"])
            
        elif index == 4:
            self.log_tableview.setColumnCount(7)
            self.log_tableview.setHorizontalHeaderLabels(["번호", "업로드 날짜", "제목", "내용", "조회수", "댓글수", "URL"])


    def _set_log_message(self, text, color):
        self.log_textedit.append(text)

    def update_ui(self, result):
        if self.is_finished:
            pass
        self.url_btn.setEnabled(True)
        self.url_textedit.setEnabled(True)
        self.target_combox.setEnabled(True)
        self.excel_save_btn.setEnabled(True)
        self.filename_label.setEnabled(True)

    def start_save(self):
        # TODO : 추후 추가
        if self.file_textedit.toPlainText() == "":
            self._set_log_message("파일명을 입력해주세요.", "red")
            return
        self.file_textedit.setEnabled(False)
        self.excel_save_btn.setEnabled(False)
        self.filename_label.setEnabled(False)

        self.result = [
            [1, "2021-08-10", "콘텐츠 유형", "내용", 100, "https://www.naver.com"],
            [2, "2021-08-10", "콘텐츠 유형", "내용", 100, "https://www.naver.com"],
            [3, "2021-08-10", "콘텐츠 유형", "내용", 100, "https://www.naver.com"],
            [4, "2021-08-10", "콘텐츠 유형", "내용", 100, "https://www.naver.com"],
            [5, "2021-08-10", "콘텐츠 유형", "내용", 100, "https://www.naver.com"],
            [6, "2021-08-10", "콘텐츠 유형", "내용", 100, "https://www.naver.com"],
            [7, "2021-08-10", "콘텐츠 유형", "내용", 100, "https://www.naver.com"],
            [8, "2021-08-10", "콘텐츠 유형", "내용", 100, "https://www.naver.com"],
            [9, "2021-08-10", "콘텐츠 유형", "내용", 100, "https://www.naver.com"],
            [10, "2021-08-10", "콘텐츠 유형", "내용", 100, "https://www.naver.com"],
        ]
        self.save_task = SaveTask(self, self.file_textedit.toPlainText(), self.result, self.target_combox.currentIndex())
        self.save_task.signals.finished.connect(self.update_ui)
        self.thread_pool.start(self.save_task)

    def start_search(self):
        # TODO : 추후 추가
        if self.url_textedit.toPlainText() == "":
            self._set_log_message("URL을 입력해주세요.", "red")
            return
        

        self.url_btn.setEnabled(False)
        self.url_textedit.setEnabled(False)
        self.target_combox.setEnabled(False)
        
        self.search_task = SearchTask(self, self.url_textedit.toPlainText())
        # connect는 search_task가 끝나면 update_ui를 실행하라는 의미
        self.search_task.signals.finished.connect(self.update_ui)
        self.thread_pool.start(self.search_task)

    def perform_search(self):        
        return []