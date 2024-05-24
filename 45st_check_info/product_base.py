# import debugpy
from PySide6.QtCore import QRunnable, QThreadPool, QObject, Signal
from PySide6.QtWidgets import QApplication, QMainWindow
import debugpy

from ui import Ui_MainWindow

from logic import _main_logic
from PySide6.QtWidgets import QTableWidgetItem

class WorkerSignals(QObject):
    finished = Signal(list)

class SearchTask(QRunnable):
    def __init__(self, main_window):
        super().__init__()
        self.main_window = main_window
        self.signals = WorkerSignals()

    def run(self):
        result = [] # 검색 로직 삽입
        result = _main_logic(self.main_window.label_change, self.main_window.input.text())
        self.signals.finished.emit(result)

class MainWindow(QMainWindow, Ui_MainWindow):
    def __init__(self, *args, **kwargs):
        super(MainWindow, self).__init__(*args, **kwargs)
        self.setupUi(self)
        self.thread_pool = QThreadPool()
        self.is_finished = False
        self.input.textChanged.connect(self._set_default_data)
        self.init_ui()

    def init_ui(self):
        self.start_btn.setEnabled(False)
        self.start_btn.clicked.connect(self.start_search)
        self._set_default_data()

    def _set_default_data(self):
        if self.input.text().count(".") >= 2:
            self.start_btn.setEnabled(True)

    def label_change(self, text):
        self.ouput_label.setText(text)

    def update_ui(self, result):
        print(result)
        self.result = result
        self.start_btn.setEnabled(True)
        self.start_btn.setText("검색")
        self.port_table.setEnabled(True)
        self.input.setEnabled(True)
        self.ouput_label.setText("검색 완료")

        self.port_table.setRowCount(len(result))
        for i, row in enumerate(result):
            for j, item in enumerate(row):
                self.port_table.setItem(i, j, QTableWidgetItem(str(item)))
        return result

    def start_search(self):
        self.start_btn.setEnabled(False)
        self.start_btn.setText("검색중")
        self.port_table.setEnabled(False)
        self.input.setEnabled(False)
        self.result = []
        self.search_task = SearchTask(self)
        self.search_task.signals.finished.connect(self.update_ui)
        self.thread_pool.start(self.search_task)

if __name__ == "__main__":
    app = QApplication()
    window = MainWindow()
    window.show()
    app.exec()
