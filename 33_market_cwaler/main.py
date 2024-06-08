

import json
import os
import time

import openpyxl
from openpyxl.styles import Color
from openpyxl.styles import PatternFill
from drvier_utils import _driver_init
from markets.ABCMart import ABCMart
from markets.FolderMart import FolderMart
from markets.KassinMart import KassinaMart
from markets.OnTheSpotMart import OnTheSpotMart
from markets.SsgMart import SsgMart
from markets.LotteonMart import LotteonMart
from markets.MusinsaMart import MusinsaMart
from markets.OkmallMart import OkmallMart
from markets.Nike import Nike
from debugpy import debug_this_thread

from ui import Ui_MainWindow
from form import Ui_Form
from fileform import Ui_Form as Ui_FileForm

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

    #3차
    Nike(url_file_name, out_file_name, driver)

class WorkerSignals(QObject):
    finished = Signal(list)

class SearchTask(QRunnable):
    def __init__(self, main_window):
        super().__init__()
        self.main_window = main_window
        self.signals = WorkerSignals()

    def run(self):
        # debug_this_thread()
        result = self.main_window.perform_search()
        self.signals.finished.emit(result)

class DelayDialog(QDialog, Ui_Form):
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
            'Okmall_max': self.Okmall_max_spin.value(),
            'Nike_min': self.Nike_min_spin.value(),
            'Nike_max': self.Nike_max_spin.value()
        }
        with open('delay.json', 'w', encoding='utf-8') as f:
            json.dump(delay, f, ensure_ascii=False, indent=4)
        self.close()


class FileDialog(QDialog, Ui_FileForm):
    def __init__(self, *args, **kwargs):
        super(FileDialog, self).__init__(*args, **kwargs)
        self.setupUi(self)
        self.init_ui()
    
    def init_ui(self):
        self.Btn_result.setEnabled(False)
        self.Btn_file1.clicked.connect(self.fileopen1)
        self.Btn_file2.clicked.connect(self.fileopen2)
        self.Btn_result.clicked.connect(self.compare_file)

    def fileopen1(self):
        self.file_name1 = QFileDialog.getOpenFileName(self, 'Open file', './', 'Excel files (*.xlsx)')[0]
        self.file_line1.setText(self.file_name1)
        self.check_file()

    def fileopen2(self):
        self.file_name2 = QFileDialog.getOpenFileName(self, 'Open file', './', 'Excel files (*.xlsx)')[0]
        self.file_line2.setText(self.file_name2)
        self.check_file()

    def check_file(self):
        if self.file_line1.text() and self.file_line2.text():
            self.Btn_result.setEnabled(True)
        else:
            self.Btn_result.setEnabled(False)

    def compare_file(self):
        red_fill = PatternFill(start_color="FF8888", end_color="FF8888", fill_type="solid")
        blue_fill = PatternFill(start_color="8888FF", end_color="8888FF", fill_type="solid")

        # 새로운 워크북 생성
        wb_result = openpyxl.Workbook()

        # wb1과 wb2 읽어오기
        wb1 = openpyxl.load_workbook(self.file_name1)
        wb2 = openpyxl.load_workbook(self.file_name2)

        for sheet_name in wb1.sheetnames:
            if sheet_name in wb2.sheetnames:
                ws1 = wb1[sheet_name]
                ws2 = wb2[sheet_name]

                if sheet_name not in wb_result.sheetnames:
                    wb_result.create_sheet(sheet_name)
                ws_result = wb_result[sheet_name]

                max_row = max(ws1.max_row, ws2.max_row)
                max_col = max(ws1.max_column, ws2.max_column)

                for r in range(1, max_row + 1):
                    ws1_row_values = [ws1.cell(row=r, column=c).value for c in range(1, max_col + 1)]
                    ws2_row_values = [ws2.cell(row=r, column=c).value for c in range(1, max_col + 1)]

                    for c in range(1, max_col + 1):
                        ws1_value = ws1_row_values[c-1]
                        ws2_value = ws2_row_values[c-1]

                        # 기본 값 설정: ws1 또는 ws2 값 중 하나를 사용
                        ws_result.cell(row=r, column=c).value = ws1_value if ws1_value is not None else ws2_value

                        # ws1에만 있는 값은 파란색으로
                        if ws1_value is not None and ws1_value not in ws2_row_values:
                            ws_result.cell(row=r, column=c).fill = blue_fill
                        # ws2에만 있는 값은 붉은색으로
                        # elif ws2_value is not None and ws2_value not in ws1_row_values:
                        #     ws_result.cell(row=r, column=c).fill = red_fill
                        # 둘 다 있거나 둘 다 없는 경우는 아무것도 하지 않습니다.
        # 첫 번째 빈 시트 삭제
        if 'Sheet' in wb_result.sheetnames:
            wb_result.remove(wb_result['Sheet'])

        # 결과 파일 저장
        file_time = f'{time.strftime("%Y%m%d_%H%M")}.xlsx'   
        wb_result.save('비교_결과_'+file_time)
        os.system('msg * "완료"')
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
        self.Btn_linkfile.clicked.connect(self.fileopen)
        self.Btn_comparison.clicked.connect(self.open_file_dialog)
        self.Btn_Start.setEnabled(False)

    def start_search(self):
        self.Btn_Start.setEnabled(False)
        worker = SearchTask(self)
        worker.signals.finished.connect(self.search_finished)
        self.threadpool.start(worker)

    def open_file_dialog(self):
        self.dialog = FileDialog()
        self.dialog.show()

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
        self.dialog = DelayDialog()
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
            # if self.checkBox_Nike.isChecked():
            #     Nike(url_file_name, out_file_name, driver)
        driver.quit()
        return ['완료']

if __name__ == "__main__":
    app = QApplication()
    window = MainWindow()
    window.show()
    app.exec()


# 실행파일 만들기
# pyinstaller --onefile --noconsole main.py
# pyinstaller --onefile main.py
# pyside6-uic ui.ui -o ui.py
# pyside6-uic form.ui -o form.py
# pyside6-uic fileform.ui -o fileform.py