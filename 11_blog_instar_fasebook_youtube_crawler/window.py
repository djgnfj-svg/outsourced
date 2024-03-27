'''
pyside6-uic 11base.ui -o ui.py

pyinstaller --onefile --add-data "assets;assets" --add-data "task.py;." --add-data "excel_save.py;." --add-data "fasebook.py;." --add-data "function.py;." --add-data "instagram.py;." --add-data "naverblog.py;." --add-data "util.py;." --add-data "youtube.py;." main.py
'''

# import debugpy
from datetime import datetime

from PySide6.QtCore import QThreadPool
from PySide6.QtWidgets import QMainWindow
from task import SaveTask, SearchTask

from ui import Ui_MainWindow

#1.인스타 2.페북 3.블로그 4.유튜브
def _url_validation(url, index):
    if index == 1:
        if url.find("instagram.com") == -1:
            return False
    elif index == 2:
        if url.find("facebook.com") == -1:
            return False
    elif index == 3:
        if url.find("blog.naver.com") == -1:
            return False
    elif index == 4:
        if url.find("youtube.com") == -1:
            return False
    return True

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
        self.log_textedit.setEnabled(True)
        self.excel_save_btn.setEnabled(False)
        self.filename_label.setEnabled(False)
        self.file_textedit.setEnabled(False)
        self.year_combo.setEnabled(False)

        self.instar_id_label.hide()
        self.instar_pw_label.hide()
        self.instar_id.hide()
        self.instar_pw.hide()

        
        self.target_combox.currentIndexChanged.connect(self._update_tableview)
        self.url_btn.clicked.connect(self.start_search)
        self.excel_save_btn.clicked.connect(self.start_save)

        self._set_log_message("프로그램을 시작합니다.", "blue")
        self._set_log_message("검색할 사이트를 선택해주세요.", "blue")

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
        self.year_combo.setEnabled(True)
        self.log_tableview.setColumnWidth(0, 10)
        self.log_tableview.setColumnCount(7)
        if index == 1:
            self.instar_pw_label.show()
            self.instar_id_label.show()
            self.instar_id.show()
            self.instar_pw.show()
            self.log_tableview.setHorizontalHeaderLabels(["번호", "업로드 날짜", "콘텐츠 유형", "내용", "좋아요수", "댓글수", "URL"])
        elif index == 2:
            self.instar_pw_label.hide()
            self.instar_id_label.hide()
            self.instar_id.hide()
            self.instar_pw.hide()
            self.log_tableview.setHorizontalHeaderLabels(["번호", "업로드 날짜", "콘텐츠 유형", "내용", "좋아요수", "댓글수", "URL"])
        elif index == 3:
            self.instar_pw_label.hide()
            self.instar_id_label.hide()
            self.instar_id.hide()
            self.instar_pw.hide()
            self.log_tableview.setHorizontalHeaderLabels(["번호", "업로드 날짜", "제목", "내용", "공감수", "댓글수", "URL"])
        elif index == 4:
            self.instar_pw_label.hide()
            self.instar_id_label.hide()
            self.instar_id.hide()
            self.instar_pw.hide()
            self.log_tableview.setHorizontalHeaderLabels(["번호", "업로드 날짜", "제목", "내용", "조회수", "댓글수", "URL"])


    def _set_log_message(self, text, color):
        now = datetime.now()
        time_string = now.strftime("%H:%M")
        colored_text = f'<p style="color:{color};">{text} [{time_string}]</p>'
        self.log_textedit.append(colored_text)

    def update_ui(self, result):
        if result == []:
            self._set_log_message("검색 결과가 없습니다.", "red")
            return
        else:
            self._set_log_message("저장 가능해 졌습니다.", "green")
            self.result = result
            self.excel_save_btn.setEnabled(True)
            self.file_textedit.setEnabled(True)
            self.filename_label.setEnabled(True)

    def update_save_ui(self, result):
        if result == True:
            self.file_textedit.setEnabled(False)
            self.excel_save_btn.setEnabled(False)
            self.filename_label.setEnabled(False)
            self.url_textedit.setEnabled(False)
            self.url_btn.setEnabled(False)
            self.target_combox.setEnabled(False)
            self._set_log_message("저장이 완료되었습니다. 다시검색하려면 프로그램을 재시작해주세요.", "blue")
        else :
            self._set_log_message("저장에 실패하였습니다. 같은 이름의파일이 있는지 확인해 주세요.", "red")
            self.file_textedit.setEnabled(True)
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

        self.save_task = SaveTask(self, self.file_textedit.toPlainText(), self.result, self.target_combox.currentIndex())
        self.save_task.signals.save_finished.connect(self.update_save_ui)
        self.thread_pool.start(self.save_task)

    def start_search(self):
        if self.url_textedit.text() == "":
            self._set_log_message("URL을 입력해주세요.", "red")
            return
        
        if _url_validation(self.url_textedit.text(), self.target_combox.currentIndex()) == False:
            self._set_log_message("URL과 테그가 일치하지 않습니다. 확인후 다시시도해주세요.", "red")
            return
        
        if self.target_combox.currentIndex() == 1:
            if self.instar_id.text() == "" or self.instar_pw.text() == "":
                self._set_log_message("인스타그램은 아이디와 비밀번호를 입력해주세요.", "red")
                return

        self.url_btn.setEnabled(False)
        self.url_textedit.setEnabled(False)
        self.target_combox.setEnabled(False)
        self.instar_id.setEnabled(False)
        self.instar_pw.setEnabled(False)
        self.year_combo.setEnabled(False)
        
        self.search_task = SearchTask(self, self.url_textedit.text())
        self.search_task.signals.finished.connect(self.update_ui)
        self.thread_pool.start(self.search_task)
