import time

from datetime import datetime, timedelta
from PySide6.QtCore import QDate, QRunnable, QThreadPool, QObject, Signal
from PySide6.QtWidgets import QTableWidgetItem
from PySide6.QtWidgets import QApplication, QMainWindow
from PySide6.QtGui import QMovie

from functions import after_sale_service_sellect, driver_init, driver_login, excel_save, get_buylist, order_type_sellect, review_status_sellect, search_taobao, trans_status_sellect
from ui import Ui_MainWindow

class WorkerSignals(QObject):
    finished = Signal(list)


class SearchTask(QRunnable):
    def __init__(self, main_window):
        super().__init__()
        self.main_window = main_window
        self.signals = WorkerSignals()
        self.is_stopped = False

    def run(self):
        result = self.main_window.perform_search()
        self.signals.finished.emit(result)

    def stop(self):
        self.is_stopped = True

class MainWindow(QMainWindow, Ui_MainWindow):
    def __init__(self, *args, **kwargs):
        super(MainWindow, self).__init__(*args, **kwargs)
        self.setupUi(self)
        self.init_ui()
        self.thread_pool = QThreadPool()

    def init_ui(self):
        self.search_btn.clicked.connect(self.start_search)
        self.excel_save_btn.clicked.connect(self.save)
        self.search_stop_btn.clicked.connect(self.stop_search)

        self.excel_save_btn.setEnabled(False)
        self.search_stop_btn.setEnabled(False)
        self.pretableView.setEnabled(False)
        
        self.loding_label.setScaledContents(True)  # 라벨에 맞게 내용 크기 조정
        self.loding_label.hide()

        self._set_deflut_data()

    def _set_deflut_data(self):
        # 날짜 초기화
        current_year = QDate.currentDate().year()
        self.startdate.setDate(QDate(current_year, 1, 1))
        self.startdate.setMaximumDate(QDate.currentDate())
        self.enddate.setDate(QDate.currentDate())
        self.enddate.setMaximumDate(QDate.currentDate())

        # 콤보박스 초기화
        self.order_type_comboBox.addItem("전체")
        self.order_type_comboBox.addItem("항공권 주문")
        self.order_type_comboBox.addItem("디지털 주문")
        self.order_type_comboBox.addItem("제품저정관리명령")
        self.order_type_comboBox.addItem("온라인 게임 주문")
        self.order_type_comboBox.addItem("호텔 주문")
        self.order_type_comboBox.addItem("보험 주문")
        self.order_type_comboBox.addItem("기업 구매 주문")

        self.Trans_status_comboBox.addItem("전체")
        self.Trans_status_comboBox.addItem("내 평가가 필요해")
        self.Trans_status_comboBox.addItem("나는 평가했다.")
        self.Trans_status_comboBox.addItem("상대방이 댓글을 달았내요")
        self.Trans_status_comboBox.addItem("양측 모두 의견을 밝혔습니다.")

        self.review_status_comboBox.addItem("전체")
        self.review_status_comboBox.addItem("구매자의 결제를 기다리는 중")
        self.review_status_comboBox.addItem("결제 확인 중")
        self.review_status_comboBox.addItem("구매자가 지불했습니다.")
        self.review_status_comboBox.addItem("판매자가 배송함")
        self.review_status_comboBox.addItem("거래성공")
        self.review_status_comboBox.addItem("거래종료")
        self.review_status_comboBox.addItem("환불 중인 주문")

        self.after_sale_service_comboBox.addItem("전체")
        self.after_sale_service_comboBox.addItem("불평")
        self.after_sale_service_comboBox.addItem("환불")

        self.pretableView.setHorizontalHeaderLabels(["주문번호", "상품명", "상품링크", "금액", "이미지링크"])
    

    def update_ui(self, result):
        # is_finished랑 stop
        self.pretableView.setEnabled(True)
        self.excel_save_btn.setEnabled(True)
        self.pretableView.clearContents()

        self.movie = QMovie("loading.gif")
        self.loding_label.setMovie(self.movie)
        self.movie.start()

    def stop_search(self):
        print("stop_search")
        if self.search_task:
            self.search_task.stop()  # SearchTask 중지
        self.loding_label.hide()
        self.search_stop_btn.setEnabled(False)
        print("stop_search 끝")

    def start_search(self):
        self.loding_label.show()
        self.search_stop_btn.setEnabled(True)
        self.search_btn.setEnabled(False)
        self.search_btn.setText("검색중")

        self.search_task = SearchTask(self)
        self.search_task.signals.finished.connect(self.update_ui)
        self.thread_pool.start(self.search_task)

        self.search_btn.setText("검색")
        self.search_btn.setEnabled(True)

    def perform_search(self):
        # 검색버튼 누르면 테이블 초기화
        self.pretableView.clearContents()

        start_date = self.startdate.text()
        start_date = start_date + " 0:00:00"

        current_datetime = datetime.now() - timedelta(hours=1, minutes=20)
        current_time = f"{current_datetime.hour}:{current_datetime.minute}:{current_datetime.second}"
        end_date = self.enddate.text()
        end_date = end_date + " " + current_time

        product_name = self.name_input.text() if self.name_input.text() else ""
        seller_name = self.seller_input.text() if self.seller_input.text() else ""
        order_type = order_type_sellect(self.order_type_comboBox.currentText())
        trans_status =  trans_status_sellect(self.Trans_status_comboBox.currentText())
        review_status = review_status_sellect(self.review_status_comboBox.currentText())
        after_sale_service = after_sale_service_sellect(self.after_sale_service_comboBox.currentText())


        driver = driver_init()
        driver = driver_login()
        driver = search_taobao(driver, product_name, seller_name, start_date, end_date,
                      order_type, trans_status, review_status, after_sale_service)
        self.result = get_buylist(driver)

        for i in range(5):
            for j in range(5):
                self.pretableView.setItem(i, j, QTableWidgetItem(self.result[i][j]))
        return []

    def save(self):
        excel_save(self.result)


if __name__ == "__main__":
    app = QApplication()
    window = MainWindow()
    window.show()
    app.exec()
