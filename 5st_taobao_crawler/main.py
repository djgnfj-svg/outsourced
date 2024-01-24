import time
import debugpy
from datetime import datetime, timedelta
from PySide6.QtCore import QDate, QRunnable, QThreadPool, QObject, Signal
from PySide6.QtWidgets import QTableWidgetItem
from PySide6.QtWidgets import QApplication, QMainWindow
from PySide6.QtGui import QMovie
from selenium.common.exceptions import SessionNotCreatedException
from functions import after_sale_service_sellect, driver_init, driver_login, excel_save, get_buylist, get_buylist_next_page, order_type_sellect, review_status_sellect, search_taobao, trans_status_sellect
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
        self.is_finished = False
        self.is_started = False
        self.thread_pool = QThreadPool()
        self.driver = None
        self.result = []

    def init_ui(self):
        self.search_btn.clicked.connect(self.start_search)
        self.excel_save_btn.clicked.connect(self.save)
        self.search_stop_btn.clicked.connect(self.stop_search)

        self.excel_save_btn.setEnabled(False)
        self.search_stop_btn.setEnabled(False)
        self.search_stop_btn.hide()
        self.pretableView.setEnabled(False)
        
        # GIF 애니메이션 로드
        self.movie = QMovie("loading.gif")
        self.movie.setScaledSize(self.loding_label.size())  # GIF 크기 조정
        self.movie.start()
        self.loding_label.setMovie(self.movie)
        self.loding_label.setScaledContents(True)  # 라벨에 맞게 내용 크기 조정
        self.loding_label.hide()
                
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

    def stop_search(self):
        if self.search_task:
            self.search_task.stop()  # SearchTask 중지

    def start_search(self):
        self.loding_label.show()
        self.search_stop_btn.setEnabled(True)
        self.search_btn.setEnabled(False)
        self.search_btn.setText("검색중")

        self.search_task = SearchTask(self)
        self.search_task.signals.finished.connect(self.update_ui)
        self.thread_pool.start(self.search_task)

    def perform_search(self):
        # 검색버튼 누르면 테이블 초기화
        self.pretableView.clearContents()

        start_date = self.startdate.text()
        start_date = start_date + " 0:00:00"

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

        # 크롬 드라이버 초기화
        if self.driver == None:
            try:
                self.driver = driver_init()
            except SessionNotCreatedException:
                self.show_log_labal.setStyleSheet("font-size: 20px; color: red;")
                self.show_log_labal.setText("크롬이 정상적으로 시작되지 않았습니다. \n크롬을 종료하시고 프로그램을 다시 실행시켜 주세요.")
                self.excel_save_btn.setEnabled(False)
                self.search_btn.setEnabled(False)
                self.search_stop_btn.setEnabled(False)
                return []
            
        # 로그인 여부
        if not self.is_started:
            self.driver, is_robot = driver_login(self.driver)
            time.sleep(3)
            if is_robot:
                self.is_stopped = True
                self.excel_save_btn.setEnabled(False)
                self.search_btn.setEnabled(False)
                self.search_stop_btn.setEnabled(False)
                # 글자크기 키우기
                self.show_log_labal.setStyleSheet("font-size: 20px; color: red;")
                self.show_log_labal.setText("로봇 인증이 실행되었습니다. 프로그램을 종료하시고, \n기존 크롬으로 로그인 이후 다시 실행해주세요.")
                return []
            self.is_started = True
        else :
            self.driver.refresh()
            
        # self.show_log_labal.clear()
        self.show_log_labal.setStyleSheet("font-size: 20px; color: blue;")
        self.show_log_labal.setText("검색을 시작합니다. 검색량에 따라 다소 시간이 걸립니다.")
        
        self.driver.implicitly_wait(10)
        self.driver = search_taobao(self.driver, product_name, seller_name, start_date, end_date,
                    order_type, trans_status, review_status, after_sale_service)
        
        # 검색 시작
        # 출력 문자
        self.show_log_labal.clear()
        self.show_log_labal.setText("데이터 크롤링 시작합니다.")
        while True:
            if self.search_task.is_stopped:
                self.is_finished = False
                self.search_task.is_stopped = False
                return []
            
            new_buylist = get_buylist(self.driver)
            self.result.extend(new_buylist)  # 'new_buylist'를 'result'에 추가
            
            self.show_log_labal.clear()
            self.show_log_labal.setStyleSheet("font-size: 20px; color: blue;")
            self.show_log_labal.setText(f"현재까지 {len(self.result)}개의 주문을 검색하였습니다.")

            # # 테이블에 결과 출력
            self.pretableView.setRowCount(len(self.result))
            for i, row in enumerate(self.result):
                for j, item in enumerate(row):
                    if j < 5:  # 각 행은 5개의 열을 가지고 있다고 가정
                        self.pretableView.setItem(i, j, QTableWidgetItem(str(item)))

            is_end = get_buylist_next_page(self.driver)
            if is_end:
                print("다음페이지가 없습니다.")
                break


        self.is_finished = True
        self.show_log_labal.clear()
        self.show_log_labal.setStyleSheet("font-size: 20px; color: blue")
        self.show_log_labal.setText(f"총 {len(self.result)}개의 주문 검색이 완료 되었습니다.")
        self.pretableView.setEnabled(True)
        self.search_btn.setEnabled(False)
        return []

    def save(self):
        self.show_log_labal.clear()
        self.show_log_labal.setStyleSheet("font-size: 20px; color: blue")
        self.show_log_labal.setText(f"엑셀파일로 저장중입니다. 검색량에 따라 다소 시간이 걸릴 수 있습니다.")
        self.search_btn.setEnabled(False)
        self.excel_save_btn.setEnabled(False)
        self.search_stop_btn.setEnabled(False)
        save_task = SaveTask(self.result, self.show_log_labal)
        self.thread_pool.start(save_task)


if __name__ == "__main__":
    app = QApplication()
    window = MainWindow()
    window.show()
    app.exec()
