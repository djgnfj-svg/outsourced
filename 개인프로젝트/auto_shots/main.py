# -*- coding: utf-8 -*-

from functions.AI_api.write_ai_api import get_AI_summary_news
from functions.Crolling.get_news import get_news
from functions.Fix_news.AI_news_fix import fix_news
from functions.Write.auto_upload import auto_upload_tstory
from ui_untitled import Ui_MainWindow  # 변환된 .py 파일에서 클래스를 가져옴
from PySide6.QtWidgets import QApplication, QMainWindow

from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from functions.Trands.get_trands import get_Trands

class MainWindow(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super(MainWindow, self).__init__()
        self.setupUi(self)
        self.getkeyword_btn.clicked.connect(self.on_getkeywordbtn_clicked)
        self.ai_write_btn.clicked.connect(self.on_get_aiwriterbtn_clicked)
        self.upload_btn.clicked.connect(self.on_uploadblogbtn_clicked)
        

    def on_getkeywordbtn_clicked(self):
        option = Options()
        driver = webdriver.Chrome(options=option)
        self.text_log.append("검색어 가져오는 중...\n")
        
        self.trands = get_Trands(3, 'KR', driver)
        self.text_log.clear()
        self.text_log.append("TOP1 : " + self.trands[0] + "\n")
        self.text_log.append("TOP2 : " + self.trands[1] + "\n")
        self.text_log.append("TOP3 : " + self.trands[2] + "\n")
        driver.quit()


    def on_get_aiwriterbtn_clicked(self):
        self.text_log.clear()
        option = Options()
        driver = webdriver.Chrome(options=option)
        self.text_log.append("뉴스 가져오는 중...\n")
        self.news_title, self.news_counten, file_name = get_news(3, self.trands, 'KR', driver)
        self.text_log.append("뉴스 가져오기 완료\n")
        driver.quit()

        self.text_log.clear()
        self.text_log.append("AI로 블로그 글 작성 중...\n")
        self.title, self.content = fix_news(get_AI_summary_news('KR', file_name))
        self.text_log.clear()
        self.text_log.append("제목 : " + self.title + "\n")
        self.text_log.append("내용 : " + self.content + "\n")

    def on_uploadblogbtn_clicked(self):
        option = Options()
        driver = webdriver.Chrome(options=option)
        self.text_log.clear()
        self.text_log.append("블로그에 업로드 중...\n")
        auto_upload_tstory(self.title, self.content, driver)
        self.text_log.append("블로그에 업로드 완료\n")
        driver.quit()
    
if __name__ == "__main__":
    app = QApplication([])
    window = MainWindow()
    #window 이름 설정
    window.setWindowTitle("AI 블로그 글 작성기")

    #window 크기 설정

    window.show()
    app.exec()