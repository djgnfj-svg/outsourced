

import json
import os
import time
from drvier_utils import _driver_init
from markets.ABCMart import ABCMart
from markets.FolderMart import FolderMart
from markets.KassinMart import KassinaMart
from markets.OnTheSpotMart import OnTheSpotMart
from markets.SsgMart import SsgMart
from markets.LotteonMart import LotteonMart
from markets.MusinsaMart import MusinsaMart
from markets.OkmallMart import OkmallMart

from ui import Ui_MainWindow
from form import Ui_Form

from PySide6.QtCore import QRunnable, QThreadPool, QObject, Signal
from PySide6.QtWidgets import QDialog, QFileDialog
from PySide6.QtWidgets import QApplication, QMainWindow

from utils import _get_delay

def all_start(url_file_name, out_file_name, driver):
    # 1차
    ABCMart(url_file_name, out_file_name, driver)
    FolderMart(url_file_name, out_file_name, driver)
    KassinaMart(url_file_name, out_file_name, driver)
    OnTheSpotMart(url_file_name, out_file_name, driver)
    
    # 2차
    SsgMart(url_file_name, out_file_name, driver)
    LotteonMart(url_file_name, out_file_name, driver)
    MusinsaMart(url_file_name, out_file_name, driver)
    OkmallMart(url_file_name, out_file_name, driver)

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

class NewDialog(QDialog, Ui_Form):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.init_ui()

    def init_ui(self):
        # 값 설정
        self.ABC_min_spin.setValue(_get_delay('ABC_min'))
        self.ABC_max_spin.setValue(_get_delay('ABC_max'))
        self.Folder_min_spin.setValue(_get_delay('Folder_min'))
        self.Folder_max_spin.setValue(_get_delay('Folder_max'))
        self.Kasina_min_spin.setValue(_get_delay('Kasina_min'))
        self.Kasina_max_spin.setValue(_get_delay('Kasina_max'))
        self.OnTheSpot_min_spin.setValue(_get_delay('OnTheSpot_min'))
        self.OnTheSpot_max_spin.setValue(_get_delay('OnTheSpot_max'))

        self.SSG_min_spin.setValue(_get_delay('SSG_min'))
        self.SSG_max_spin.setValue(_get_delay('SSG_max'))
        self.Lotte_min_spin.setValue(_get_delay('Lotte_min'))
        self.Lotte_max_spin.setValue(_get_delay('Lotte_max'))
        self.Musinsa_min_spin.setValue(_get_delay('Musinsa_min'))
        self.Musinsa_max_spin.setValue(_get_delay('Musinsa_max'))
        self.Okmall_min_spin.setValue(_get_delay('Okmall_min'))
        self.Okmall_max_spin.setValue(_get_delay('Okmall_max'))

        #저장버튼
        self.Btn_Apply.clicked.connect(self.save_delay)
    
    def save_delay(self):
        delay = {
            'ABC_min': self.ABC_min_spin.value(),
            'ABC_max': self.ABC_max_spin.value(),
            'Folder_min': self.Folder_min_spin.value(),
            'Folder_max': self.Folder_max_spin.value(),
            'Kasina_min': self.Kasina_min_spin.value(),
            'Kasina_max': self.Kasina_max_spin.value(),
            'OnTheSpot_min': self.OnTheSpot_min_spin.value(),
            'OnTheSpot_max': self.OnTheSpot_max_spin.value(),
            'SSG_min': self.SSG_min_spin.value(),
            'SSG_max': self.SSG_max_spin.value(),
            'Lotte_min': self.Lotte_min_spin.value(),
            'Lotte_max': self.Lotte_max_spin.value(),
            'Musinsa_min': self.Musinsa_min_spin.value(),
            'Musinsa_max': self.Musinsa_max_spin.value(),
            'Okmall_min': self.Okmall_min_spin.value(),
            'Okmall_max': self.Okmall_max_spin.value()
        }
        with open('delay.json', 'w', encoding='utf-8') as f:
            json.dump(delay, f, ensure_ascii=False, indent=4)
        self.close()




class MainWindow(QMainWindow, Ui_MainWindow):
    def __init__(self, *args, **kwargs):
        super(MainWindow, self).__init__(*args, **kwargs)
        self.setupUi(self)
        self.init_ui()
        self.threadpool = QThreadPool()

    def init_ui(self):
        self.Btn_Start.clicked.connect(self.start_search)
        self.Btn_Dilei.clicked.connect(self.open_dialog)
        self.pushButton_2.clicked.connect(self.fileopen)
        self.Btn_Start.setEnabled(False)

    def start_search(self):
        self.Btn_Start.setEnabled(False)

        worker = SearchTask(self)
        worker.signals.finished.connect(self.search_finished)
        self.threadpool.start(worker)

    def fileopen(self):
        self.url_file_name = QFileDialog.getOpenFileName(self, 'Open file', './', 'Excel files (*.xlsx)')[0]
        self.lineEdit.setText(self.url_file_name)
        self.Btn_Start.setEnabled(True)
        print(self.url_file_name)
        

    def search_finished(self, result):
        print(result)
        self.close()
        os.system('msg * "완료"')

    def open_dialog(self):
        self.dialog = NewDialog()
        self.dialog.show()

    
    def perform_search(self):
        out_file_name = f'{time.strftime("%Y%m%d_%H%M")}.xlsx'        
        url_file_name = self.url_file_name

        driver = _driver_init()
        if self.checkBox_All.isChecked():
            all_start(url_file_name, out_file_name, driver)
        else :
            if self.checkBox_ABC.isChecked():
                ABCMart(url_file_name, out_file_name, driver)
            if self.checkBox_Folder.isChecked():
                FolderMart(url_file_name, out_file_name, driver)
            if self.checkBox_Kasina.isChecked():
                KassinaMart(url_file_name, out_file_name, driver)
            if self.checkBox_Onderfark.isChecked():
                OnTheSpotMart(url_file_name, out_file_name, driver)
            if self.checkBox_SSG.isChecked():
                SsgMart(url_file_name, out_file_name, driver)
            if self.checkBox_Lotte.isChecked():
                LotteonMart(url_file_name, out_file_name, driver)
            if self.checkBox_Musinsa.isChecked():
                MusinsaMart(url_file_name, out_file_name, driver)
            if self.checkBox_Okmall.isChecked():
                OkmallMart(url_file_name, out_file_name, driver)
        driver.quit()
        return ['완료']

if __name__ == "__main__":
    app = QApplication()
    window = MainWindow()
    window.show()
    app.exec()


# 실행파일 만들기
# pyinstaller --onefile --noconsole main.py
# pyside6-uic ui.ui -o ui.py
# pyside6-uic form.ui -o form.py