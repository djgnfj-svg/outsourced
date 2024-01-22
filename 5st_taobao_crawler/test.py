import time

from datetime import datetime, timedelta
from PySide6.QtCore import QDate, QRunnable, QThreadPool, QObject, Signal
from PySide6.QtWidgets import QLabel
from PySide6.QtWidgets import QApplication, QMainWindow
from PySide6.QtGui import QMovie
from selenium.common.exceptions import NoSuchElementException
from selenium.webdriver.common.by import By

from functions import after_sale_service_sellect, driver_init, excel_save, order_type_sellect, review_status_sellect, search_taobao, trans_status_sellect
from ui import Ui_MainWindow

# 워커 스레드에서 UI 업데이트를 위한 시그널 클래스
class WorkerSignals(QObject):
    finished = Signal(list)  # 검색이 완료되면 리스트를 전달하는 시그널
    update_signal = Signal(list)

# 검색 작업을 위한 QRunnable 서브클래스
class SearchTask(QRunnable):
    def __init__(self, main_window):
        super().__init__()
        self.main_window = main_window
        self.signals = WorkerSignals()
        self.is_stopped = False  # 중단 플래그

    def run(self):
        print("run 시작")
        if not self.is_stopped:
            result = self.main_window.perform_search()
            self.signals.finished.emit(result)
        print("run 끝")
    
    def stop(self):
        self.is_stopped = True  # 중단 플래그 설정
    

class MainWindow(QMainWindow, Ui_MainWindow):
    def __init__(self, *args, **kwargs):
        super(MainWindow, self).__init__(*args, **kwargs)
        self.setupUi(self)
        self.init_ui()
        self.is_finished = False
        self.thread_pool = QThreadPool()
        
    def init_ui(self):
        self.search_btn.clicked.connect(self.start_search)
        self.excel_save_btn.clicked.connect(self.save)
        self.search_stop_btn.clicked.connect(self.stop_search)

        self.excel_save_btn.setEnabled(False)
        self.search_stop_btn.setEnabled(False)
        self.pretableView.setEnabled(False)
        self.loding_label.hide()
        
        self.loding_label.setScaledContents(True)  # 라벨에 맞게 내용 크기 조정

        # GIF 애니메이션 로드
        self.movie = QMovie("loading.gif")
        self.movie.setScaledSize(self.loding_label.size())  # GIF 크기 조정
        self.loding_label.setMovie(self.movie)
        self.movie.start()

        
        self._set_default_data()

    def _set_default_data(self):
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
        # is_finished랑 self.serach_task.is_stopped로 구분해서 UI업데이트 할것
        print("업데이트 UI 시작" )
        self.search_btn.setText("검색")
        if self.search_task.is_stopped and self.is_finished:
            pass
        elif self.search_task.is_stopped and not self.is_finished:
            #검색중지
            self.search_btn.setEnabled(True)
            self.excel_save_btn.setEnabled(False)
            self.search_stop_btn.setEnabled(False)
            self.loding_label.hide()
            pass
        elif not self.search_task.is_stopped and self.is_finished:
            self.search_btn.setEnabled(True)
            self.excel_save_btn.setEnabled(True)
            self.search_stop_btn.setEnabled(False)
            self.loding_label.hide()
        else:
            self.search_btn.setEnabled(True)
            self.excel_save_btn.setEnabled(False)
            self.search_stop_btn.setEnabled(False)
            self.loding_label.hide()


        print("업데이트 UI 끝" )
        return []

    def start_search(self):
        print("start_search 시작")
        self.loding_label.show()
        self.search_stop_btn.setEnabled(True)
        self.search_btn.setEnabled(False)
        self.search_btn.setText("검색중")

        self.search_task = SearchTask(self)
        self.search_task.signals.finished.connect(self.update_ui)
        self.thread_pool.start(self.search_task)

        print("start_search 끝")

    def stop_search(self):
        print("stop_search")
        if self.search_task:
            self.search_task.stop()  # SearchTask 중지
        self.loding_label.hide()
        self.search_stop_btn.setEnabled(False)
        print("stop_search 끝")

    def perform_search(self):
        print("perform_search 시작")
        results = []
        for _ in range(5):  # 예시: 5번의 반복 작업을 수행한다고 가정
            if self.search_task.is_stopped:
                print("검색 중지됨")
                break  # 중단 플래그가 설정되면 루프를 탈출하여 검색 중단
            time.sleep(1)  # 대신 실제 검색 로직을 여기에 구현
            results.append("결과")  # 실제 로직에 따라 결과를 추가
            print("검색 결과 추가됨")
        print("perform_search 끝")

        if self.search_task.is_stopped:
            return []
        self.is_finished = True
        return results

    def save(self):
        print("save 시작")
        self.search_btn.setEnabled(False)
        self.excel_save_btn.setEnabled(False)
        self.search_stop_btn.setEnabled(False)
        self.loding_label.hide()


if __name__ == "__main__":
    app = QApplication()
    window = MainWindow()
    window.show()
    app.exec()
