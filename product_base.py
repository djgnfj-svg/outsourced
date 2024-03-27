'''
시작전 기본세팅

새폴더 만들기
cd 새폴더
python -m venv venv
venv\Scripts\activate
pip install selenium, pyinstaller, pyside6, requests, beautifulsoup4, debugpy

qt designer로 ui파일 만들기
pyside6-uic ui.ui -o ui.py

이후 from ui import Ui_MainWindow 로 ui파일 불러오기
'''

# import debugpy
from PySide6.QtCore import QRunnable, QThreadPool, QObject, Signal
from PySide6.QtWidgets import QApplication, QMainWindow

# from ui import Ui_MainWindow


class WorkerSignals(QObject):
    finished = Signal(list)

class SearchTask(QRunnable):
    def __init__(self, main_window):
        super().__init__()
        self.main_window = main_window
        self.signals = WorkerSignals()

    def run(self):
        # debugpy.debug_this_thread()
        result = self.main_window.perform_search()
        self.signals.finished.emit(result)

class MainWindow(QMainWindow, Ui_MainWindow):
    def __init__(self, *args, **kwargs):
        super(MainWindow, self).__init__(*args, **kwargs)
        self.setupUi(self)
        self.thread_pool = QThreadPool()
        self.is_finished = False

    def init_ui(self):
        # 동영상 시작등 기본 세팅
        pass

    def _set_default_data(self):
        # 기본 데이터 세팅
        pass
    
    def _set_labal(self, text, color):
        # 로그 라벨 세팅
        if self.show_log_labal.text():
            self.show_log_labal.clear()
        
        if color == "red":
            self.show_log_labal.setStyleSheet("font-size: 20px; color: red;")
        elif color == "blue":
            self.show_log_labal.setStyleSheet("font-size: 20px; color: blue;")
        elif color == "green":
            self.show_log_labal.setStyleSheet("font-size: 20px; color: green;")
        
        self.show_log_labal.setText(text)

    def update_ui(self, result):
        # start_search 함수에서 self.search_task.signals.finished.connect(self.update_ui) 로 연결
        # 검색이 완료되면 실행되는 함수 return 값은 WorkerSignals로 자료형을 정해준다.
        if self.is_finished:
            self._set_labal(f"총 {len(self.result)}개의 주문 검색이 완료 되었습니다.", "blue")
            self.search_btn.setEnabled(False)
            self.excel_save_btn.setEnabled(True)
            self.pretableView.setEnabled(True)
            self.loding_label.hide()
        return []

    def _set_driver_init(self):
        # self.driver = _driver_init()
        pass

    def _set_driver_login(self):
        # self.driver = _driver_login(self.driver, self._set_labal)
        pass

    def start_search(self):
        self._set_labal("검색을 시작합니다.", "blue")
        self.loding_label.show()
        self.search_btn.setEnabled(False)
        self.search_btn.setText("검색중")

        self.search_task = SearchTask(self)
        self.search_task.signals.finished.connect(self.update_ui)
        self.thread_pool.start(self.search_task)

    def perform_search(self):
        # 쓰레드 메인 로직
        self._set_labal("크롬을 실행합니다. 로딩이 끝날때 까지 기다려 주세요.", "blue")
        self._set_driver_init()       

        self._set_labal("로그인을 시작합니다.", "blue")
        self._set_driver_login()
        self._set_labal("로그인을 완료하였습니다.", "blue")
        
        return []

if __name__ == "__main__":
    app = QApplication()
    window = MainWindow()
    window.show()
    app.exec()
