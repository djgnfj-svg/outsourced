'''
python -m venv venv
venv\Scripts\activate
pip install openpyxl selenium requests beautifulsoup4 pyinstaller
'''

from excel_utils import _save_excel
from logic import _main_logic
from selenium import webdriver
from utils import _custom_sleep

def _driver_init():
    options = webdriver.ChromeOptions()

    # 기타 옵션
    options.add_argument("disable-gpu")
    options.add_experimental_option('useAutomationExtension', False)
    options.add_experimental_option("excludeSwitches", ["enable-logging"])

    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(8)
    driver.maximize_window()
    _custom_sleep()
    return driver

def main():
    keyword = '일본'
    driver = _driver_init()
    rtn = _main_logic(driver, keyword)
    _save_excel(rtn)
    driver.quit()

if __name__ == "__main__":
    main()
