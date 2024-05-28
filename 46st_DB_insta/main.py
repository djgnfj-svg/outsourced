'''
python -m venv venv
venv\Scripts\activate
pip install openpyxl selenium requests beautifulsoup4 pyinstaller mysql-connector-python
'''

from mydriver import _driver_init
from excel_utils import _save_excel
from logic import _main_logic

def main():
    driver = _driver_init()
    rtn = _main_logic(driver)
    _save_excel(rtn)
    driver.quit()

if __name__ == "__main__":
    # UI가 없을때
    main()

# 실행파일 만들기
# pyinstaller --onefile --noconsole main.py