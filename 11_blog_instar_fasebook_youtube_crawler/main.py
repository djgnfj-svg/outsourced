from PySide6.QtWidgets import QApplication
from window import MainWindow
from youtube import youtube
from naverblog import naver_blog
from fasebook import fasebook
from instagram import instagram
from function import _url_validation, _drvier_init, serach_main
from task import SaveTask, SearchTask
from excel_save import save_excel
from util import _custom_sleep



if __name__ == "__main__":
    app = QApplication()
    window = MainWindow()
    window.show()
    app.exec()
