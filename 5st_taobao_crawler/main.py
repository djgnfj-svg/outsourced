import time
import debugpy

# pyinstaller --onefile --noconsole  main.py

from datetime import datetime, timedelta
from PySide6.QtCore import QDate, QRunnable, QThreadPool, QObject, Signal
from PySide6.QtWidgets import QApplication, QMainWindow, QTableWidgetItem
from PySide6.QtGui import QMovie
from selenium.common.exceptions import SessionNotCreatedException, InvalidArgumentException

from functions import (
    after_sale_service_sellect,
    driver_init,
    driver_login,
    excel_save,
    get_buylist,
    get_buylist_next_page,
    order_type_sellect,
    review_status_sellect,
    search_taobao,
    trans_status_sellect
)
from ui import Ui_MainWindow


class WorkerSignals(QObject):
    finished = Signal(list)
    
class SaveTask(QRunnable):
    def __init__(self, result, log):
        super().__init__()
        self.result = result
        self.log = log

    def run(self):
        excel_save(self.result, self.log)

class SearchTask(QRunnable):
    def __init__(self, main_window):
        super().__init__()
        self.main_window = main_window
        self.signals = WorkerSignals()

    def run(self):
        result = self.main_window.perform_search()
        self.signals.finished.emit(result)

class MainWindow(QMainWindow, Ui_MainWindow):
    def __init__(self, *args, **kwargs):
        super(MainWindow, self).__init__(*args, **kwargs)
        self.setupUi(self)
        self.init_ui()
        self.is_finished = False
        self.thread_pool = QThreadPool()
        self.driver = None
        self.result = []

    def init_ui(self):
        self.search_stop_btn.hide()

        self.search_btn.clicked.connect(self.start_search)
        self.excel_save_btn.clicked.connect(self.save)
        self.excel_save_btn.setEnabled(False)
        self.pretableView.setEnabled(False)

        self.movie = QMovie("loading.gif")
        self.movie.setScaledSize(self.loding_label.size())
        self.movie.start()
        
        self.loding_label.setMovie(self.movie)
        self.loding_label.setScaledContents(True)
        self.loding_label.hide()
        self._set_default_data()

    def _set_default_data(self):
        current_year = QDate.currentDate().year()
        self.startdate.setDate(QDate(current_year, 1, 1))
        self.startdate.setMaximumDate(QDate.currentDate())
        
        self.enddate.setDate(QDate.currentDate())
        self.enddate.setMaximumDate(QDate.currentDate())
        self.order_type_comboBox.addItems(["전체", "항공권 주문", "디지털 주문", "제품저정관리명령", "온라인 게임 주문", "호텔 주문", "보험 주문", "기업 구매 주문"])
        self.Trans_status_comboBox.addItems(["전체", "내 평가가 필요해", "나는 평가했다.", "상대방이 댓글을 달았내요", "양측 모두 의견을 밝혔습니다."])
        self.review_status_comboBox.addItems(["전체", "구매자의 결제를 기다리는 중", "결제 확인 중", "구매자가 지불했습니다.", "판매자가 배송함", "거래성공", "거래종료", "환불 중인 주문"])
        self.after_sale_service_comboBox.addItems(["전체", "불평", "환불"])
        self.pretableView.setHorizontalHeaderLabels(["주문번호", "상품명", "상품링크", "금액", "이미지링크"])
    
    def _set_labal(self, text, color):
        if self.show_log_labal.text():
            self.show_log_labal.clear()
        
        if color == "red":
            self.show_log_labal.setStyleSheet("font-size: 20px; color: red;")
        elif color == "blue":
            self.show_log_labal.setStyleSheet("font-size: 20px; color: blue;")
        
        self.show_log_labal.setText(text)

    def update_ui(self, result):
        if self.is_finished:
            self._set_labal(f"총 {len(self.result)}개의 주문 검색이 완료 되었습니다.", "blue")
            self.search_btn.setEnabled(False)
            self.excel_save_btn.setEnabled(True)
            self.pretableView.setEnabled(True)
            self.loding_label.hide()
        return []

    def _set_driver_init(self):
        try:
            self.driver = driver_init()
        except SessionNotCreatedException:
            self.show_log_labal.setStyleSheet("font-size: 20px; color: red;")
            self.show_log_labal.setText("크롬이 정상적으로 시작되지 않았습니다. \n켜져있는 모든 크롬을 종료하시고 프로그램을 다시 실행시켜 주세요.")
            self.excel_save_btn.setEnabled(False)
            self.search_btn.setEnabled(False)
            self.movie.stop()
            raise SessionNotCreatedException
        except KeyError:
            self.show_log_labal.setStyleSheet("font-size: 20px; color: red;")
            self.show_log_labal.setText("user.json 파일설정이 잘못되었습니다. \nuser.json 파일 확인 후 다시 실행시켜 주세요.")
            self.excel_save_btn.setEnabled(False)
            self.search_btn.setEnabled(False)
            self.movie.stop()
            raise KeyError
        except:
            self.show_log_labal.setStyleSheet("font-size: 20px; color: red;")
            self.show_log_labal.setText("user.json을 확인해주세요.")
            self.excel_save_btn.setEnabled(False)
            self.search_btn.setEnabled(False)
            self.movie.stop()
            raise

    def _set_driver_login(self):
        self.driver, is_robot = driver_login(self.driver, self._set_labal)
        if is_robot:
            self._set_labal("로봇 인증이 실행되었습니다. 크롬과, 프로그램을 종료해주세요 \
                            \n기존 크롬으로 로그인 이후 다시 실행해주세요.", "red")
            self.excel_save_btn.setEnabled(False)
            self.search_btn.setEnabled(False)
            self.movie.stop()
            raise InvalidArgumentException
        else :
            self.search_btn.setEnabled(True)

    def _set_filter_taobao(self):
        start_date = self.startdate.text() + " 0:00:00"
        if self.enddate.text() == QDate.currentDate().toString("yyyy-MM-dd"):
            current_datetime = datetime.now() - timedelta(hours=1, minutes=20)
            current_time = f"{current_datetime.hour}:{current_datetime.minute}:{current_datetime.second}"
            end_date = self.enddate.text() + " " + current_time
        else:
            end_date = self.enddate.text() + " 9:59:00"
        product_name = self.name_input.text() if self.name_input.text() else ""
        seller_name = self.seller_input.text() if self.seller_input.text() else ""
        order_type = order_type_sellect(self.order_type_comboBox.currentText())
        trans_status =  trans_status_sellect(self.Trans_status_comboBox.currentText())
        review_status = review_status_sellect(self.review_status_comboBox.currentText())
        after_sale_service = after_sale_service_sellect(self.after_sale_service_comboBox.currentText())
        
        return search_taobao(self.driver, product_name, seller_name, start_date, end_date,
                    order_type, trans_status, review_status, after_sale_service)


    def start_search(self):
        self._set_labal("검색을 시작합니다.", "blue")
        self.loding_label.show()
        self.search_btn.setEnabled(False)
        self.search_btn.setText("검색중")

        # TODO : start했는데 버그가 생기면 raice로 특정 에러 뱉고 그거 받으면 오류 뱉고 끝내기
        self.search_task = SearchTask(self)
        self.search_task.signals.finished.connect(self.update_ui)
        self.thread_pool.start(self.search_task)

    def perform_search(self):
        self._set_labal("크롬을 실행합니다. 로딩이 끝날때 까지 기다려 주세요.", "blue")
        self._set_driver_init()       

        self._set_labal("로그인을 시작합니다.", "blue")
        self._set_driver_login()
        self._set_labal("로그인을 완료하였습니다.", "blue")
        
        self._set_labal("필터를 세팅합니다.", "blue")
        self.driver = self._set_filter_taobao()
        self._set_labal("필터 세팅이 완료되었습니다. 데이터 크롤링 시작합니다.", "blue")

        base_count = 0
        while True:
            new_buylist = get_buylist(self.driver, self.show_log_labal, base_count)
            self.result = new_buylist + self.result
            
            self.pretableView.setRowCount(len(self.result))
            for i, row in enumerate(self.result):
                for j, item in enumerate(row):
                    if j < 5:
                        self.pretableView.setItem(i, j, QTableWidgetItem(str(item)))
            
            if get_buylist_next_page(self.driver):
                print("다음페이지가 없습니다.")
                break
            base_count += len(new_buylist)

        self.is_finished = True
        return []

    def save(self):
        self.show_log_labal.clear()
        self.show_log_labal.setStyleSheet("font-size: 20px; color: blue")
        self.show_log_labal.setText(f"엑셀파일로 저장중입니다. 검색량에 따라 다소 시간이 걸릴 수 있습니다.")
        self.search_btn.setEnabled(False)
        self.excel_save_btn.setEnabled(False)

        self.pretableView.setEnabled(True)

        save_task = SaveTask(self.result, self.show_log_labal)
        self.thread_pool.start(save_task)


if __name__ == "__main__":
    app = QApplication()
    window = MainWindow()
    window.show()
    app.exec()
