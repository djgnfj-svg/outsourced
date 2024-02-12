from PySide6.QtCore import QRunnable, QObject, Signal
from excel_save import save_excel

from function import serach_main

import debugpy

class WorkerSignals(QObject):
    finished = Signal(list)

class SaveTask(QRunnable):
    def __init__(self, main_window, filename, result, target):
        super().__init__()
        self.main_window = main_window
        self.filename = filename
        self.result = result
        self.target = target
        self.signals = WorkerSignals()

    def run(self):
        # debugpy.debug_this_thread()
        save_excel(self.filename, self.result, self.target)
        pass

class SearchTask(QRunnable):
    def __init__(self, main_window, url):
        super().__init__()
        self.main_window = main_window
        self.url = url
        self.signals = WorkerSignals()

    def run(self):
        debugpy.debug_this_thread()
        self.main_window.is_finished = True
        self.main_window._set_log_message("검색을 시작합니다.", "blue")
        index = self.main_window.target_combox.currentIndex()
        #TODO : 추후 변경
        # url = self.main_window.url_textedit.toPlainText()
        blog_url1 = "https://blog.naver.com/go_edu"
        # blog_url1 = "https://blog.naver.com/kikikata"
        # blog_url1 = "https://blog.naver.com/mango456"


        # you_url1 = "https://www.youtube.com/@GoeEduNews"
        you_url1 = "https://www.youtube.com/@ParkRiverMountain"
        # you_url1 = "https://www.youtube.com/@Go3EduNews"
        fase_url = "https://www.facebook.com/kgedu1"
        ins_url = "https://www.instagram.com/gyeonggiedu_official"

        result = serach_main(self.main_window, index, self.url)
        self.signals.finished.emit(result)
        return result
        