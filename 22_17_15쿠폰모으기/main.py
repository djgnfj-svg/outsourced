import os
import openpyxl

from util import _custom_sleep, _driver_init, _driver_restart
from save import _save_excel

from lotte import lotte
from wemakeprice import wemakeprice
from gmarket import gmarket
from auction import auction

def finalize(lotte_rtn, wemakeprice_rtn, gmarket_rtn, auction_rtn, driver):
    _save_excel(lotte_rtn, wemakeprice_rtn, gmarket_rtn, auction_rtn)
    # 드라이버가 켜져있다면
    try :
        driver.close()
        driver.quit()
    except Exception as e:
        pass
def set_urls():
    wb = openpyxl.load_workbook('result.xlsx')
    ws = wb.active 
    lotte_urls = [ws.cell(i, 3).value for i in range(2, ws.max_row+1)]
    wemakeprice_urls = [ws.cell(i, 6).value for i in range(2, ws.max_row+1)]
    gmarket_urls = [ws.cell(i, 9).value for i in range(2, ws.max_row+1)]
    auction_urls = [ws.cell(i, 12).value for i in range(2, ws.max_row+1)]
    wb.close()
    return lotte_urls, wemakeprice_urls, gmarket_urls, auction_urls

def main():
    lotte_rtn = []
    wemakeprice_rtn = []
    gmarket_rtn = []
    auction_rtn = []

    lotte_urls, wemakeprice_urls, gmarket_urls, auction_urls = set_urls()
    driver = _driver_init()

    try:
        lotte_rtn = lotte(driver, lotte_urls)
        if "error" in lotte_rtn:
            raise Exception(f"Error: {lotte_rtn['error']}, Result: {lotte_rtn['lotte_rtn']}")

        driver = _driver_restart(driver)
        wemakeprice_rtn = wemakeprice(driver, wemakeprice_urls)
        if "error" in wemakeprice_rtn:
            raise Exception(f"Error: {wemakeprice_rtn['error']}, Result: {wemakeprice_rtn['wemakeprice_rtn']}")
        
        driver = _driver_restart(driver)
        gmarket_rtn = gmarket(driver, gmarket_urls)
        if "error" in gmarket_rtn:
            raise Exception(f"Error: {gmarket_rtn['error']}, Result: {gmarket_rtn['gmarket_rtn']}")

        driver = _driver_restart(driver)
        auction_rtn = auction(driver, auction_urls)
        if "error" in auction_rtn:
            raise Exception(f"Error: {auction_rtn['error']}, Result: {auction_rtn['action_rtn']}")

    except Exception as e:
        if isinstance(lotte_rtn, dict) and 'lotte_rtn' in lotte_rtn:
            lotte_rtn = lotte_rtn['lotte_rtn']
        elif isinstance(wemakeprice_rtn, dict) and 'wemakeprice_rtn' in wemakeprice_rtn:
            wemakeprice_rtn = wemakeprice_rtn['wemakeprice_rtn']
        elif isinstance(gmarket_rtn, dict) and 'gmarket_rtn' in gmarket_rtn:
            gmarket_rtn = gmarket_rtn['gmarket_rtn']
        elif isinstance(auction_rtn, dict) and 'auction_rtn' in auction_rtn:
            auction_rtn = auction_rtn['auction_rtn']
        finalize(lotte_rtn, wemakeprice_rtn, gmarket_rtn, auction_rtn, driver)
        os.system('msg * "작업중 오류가 발생했습니다. 엑셀을 확인 하시고 다시 실행해 주세요"')
        raise e
    finalize(lotte_rtn, wemakeprice_rtn, gmarket_rtn, auction_rtn, driver)
    os.system('msg * "작업이 완료되었습니다."') 

if __name__ == "__main__":
    # driver = _driver_init()
    # try:
    main()
    # except Exception as e:
    #     os.system('msg * "작업중 오류가 발생했습니다. 엑셀을 확인 하시고 다시 실행해 주세요"')
    # else:
    #     os.system('msg * "작업이 완료되었습니다."')


# 실행파일 만들기
# pyinstaller --onefile --noconsole main.py
