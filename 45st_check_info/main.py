'''
ui가 있을때
python -m venv venv
venv\Scripts\activate
pip install openpyxl selenium requests beautifulsoup4 pyinstaller pyside6 debugpy
pyside6-uic ui.ui -o ui.py
'''

from PySide6.QtWidgets import QApplication

from product_base import MainWindow
from mydriver import _driver_init
from excel_utils import _save_excel
from logic import _main_logic

def product_main():
    app = QApplication()
    window = MainWindow()
    window.show()
    app.exec()

if __name__ == "__main__":
    # UI가 있을때
    product_main()
    

# 실행파일 만들기
# pyinstaller --onefile --noconsole main.py