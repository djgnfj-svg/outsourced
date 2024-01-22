# -*- coding: utf-8 -*-
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import StaleElementReferenceException
import time
import datetime
import pandas as pd

# 데이터가 있을때 없을때 많을때를 예외처리해야한다. 처음부터 진행

# #0-1. 바이비트 URL
bybit_url = 'https://www.bybit.com/copyTrade/trade-center/detail?leaderMark=TmVgkTVBM9weSa%2ByxdL%2F3w%3D%3D&profileDay=30&copyFrom=CTIndex'

# #0-2 바이낸스 URL
binance_url = 'https://www.binance.com/en/copy-trading/lead-details/3674713871828527105?timeRange=90D'

# #0-3 바이겟 URL
bitget_url = 'https://www.bitget.com/en-GB/copytrading/trader/b1b14c7686b53a53a090/futures'

test_count = 0
while True:
    test_count += 1
    print(f"===========[{test_count}]번째 크롤링 시작합니다.===========")
    # 0. 기존 셋업
    options = webdriver.ChromeOptions()
    options.add_experimental_option("excludeSwitches", ["enable-logging"])
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    driver.maximize_window()
    wait = WebDriverWait(driver, 10)
    
    # 1. 바이비트 크롤링
    driver.get(bybit_url)
    wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="radix-:r0:-trigger-orders"]')))

    def collect_data_from_page(driver):
        # 현재 페이지의 데이터를 추출하는 코드
        datas = []
        try :
            names = driver.find_elements(By.XPATH, '//*[@id="radix-:r0:-content-orders"]/div[1]/div[2]/div/div/div/div/div/div/div/table/tbody/tr/td[1]/div/div[1]/span[1]')
            positions = driver.find_elements(By.XPATH, '//*[@id="radix-:r0:-content-orders"]/div[1]/div[2]/div/div/div/div/div/div/div/table/tbody/tr/td[1]/div/div[1]/span[2]')
            leverages = driver.find_elements(By.XPATH, '//*[@id="radix-:r0:-content-orders"]/div[1]/div[2]/div/div/div/div/div/div/div/table/tbody/tr/td[1]/div/div[2]')
            entry_prices = driver.find_elements(By.XPATH, '//*[@id="radix-:r0:-content-orders"]/div[1]/div[2]/div/div/div/div/div/div/div/table/tbody/tr/td[2]')
            market_prices = driver.find_elements(By.XPATH, '//*[@id="radix-:r0:-content-orders"]/div[1]/div[2]/div/div/div/div/div/div/div/table/tbody/tr/td[3]')
            ord_qt = driver.find_elements(By.XPATH, '//*[@id="radix-:r0:-content-orders"]/div[1]/div[2]/div/div/div/div/div/div/div/table/tbody/tr/td[4]')
            unrealizedpnl = driver.find_elements(By.XPATH, '//*[@id="radix-:r0:-content-orders"]/div[1]/div[2]/div/div/div/div/div/div/div/table/tbody/tr/td[5]')
            for i in range(len(names)):
                data = [names[i].text, positions[i].text, leverages[i].text, entry_prices[i].text, market_prices[i].text, ord_qt[i].text, unrealizedpnl[i].text]
                datas.append(data)
        except:
            pass
        if names == []:
            print("[바이비트] 데이터가 없는 유저입니다.")
            return False
            
        return datas


    bybiy_data = []

    #Trades 탭을 클릭
    trades_tab = driver.find_element(By.XPATH, '//*[@id="radix-:r0:-trigger-orders"]')
    trades_tab.click()
    time.sleep(2)

    # 페이지 넘버 요소를 찾고 각 페이지를 순회
    page_numbers = driver.find_elements(By.XPATH, '//*[@id="radix-:r0:-content-orders"]/div[1]/div[2]/div/div/div/div/ul/li')

    # #화면에 페이지가 없을경우 클릭할 수 없어서 스크롤을 내린다.
    driver.execute_script("window.scrollBy(0, 500)") 
    time.sleep(2)

    if len(page_numbers) == 0:
        page_data = collect_data_from_page(driver)
        if page_data:
            bybiy_data.extend(page_data)
            print('[바이비트] 페이지가 없는 유저입니다.')
    else:
        for i in range(2, len(page_numbers)):  # 첫 번째와 마지막 '이전', '다음' 버튼을 제외한 페이지 수에 맞게 반복
            page_number = driver.find_element(By.XPATH, f'//*[@id="radix-:r0:-content-orders"]/div[1]/div[2]/div/div/div/div/ul/li[{i}]')
            page_number.click()
            
            WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, '//*[@id="radix-:r0:-content-orders"]/div[1]/div[2]/div/div/div/div/div/div/div/table')))
            
            # 현재 페이지의 데이터를 수집
            page_data = collect_data_from_page(driver)
            bybiy_data.extend(page_data)
            
            time.sleep(2)

    if len(bybiy_data) != 0:
        bybit_data_df = pd.DataFrame(bybiy_data, columns=['symbol', 'side', 'position', 'entry_price', 'market_price', 'order_qty', 'unrealized_PnL'])
        print("==========바이비트 데이터 입니다.==========")
        print(bybit_data_df.head())



    # 2. 바이낸스 크롤링
    driver.get(binance_url)
    time.sleep(5)
    wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="onetrust-reject-all-handler"]')))

    cookie_btn = driver.find_element(By.XPATH, '//*[@id="onetrust-reject-all-handler"]').click()
    time.sleep(1)

    binance_data = []

    try : 
        binance_symbols = driver.find_elements(By.XPATH, '//*[@id="__APP"]/div[3]/div[2]/div/div/div[2]/div/div/div/div/div/div[2]/table/tbody/tr/td[1]/div/div[1]')
        binance_positions = driver.find_elements(By.XPATH, '//*[@id="__APP"]/div[3]/div[2]/div/div/div[2]/div/div/div/div/div/div[2]/table/tbody/tr/td[1]/div/div[2]')
        binance_size = driver.find_elements(By.XPATH, '//*[@id="__APP"]/div[3]/div[2]/div/div/div[2]/div/div/div/div/div/div[2]/table/tbody/tr/td[2]')
        binance_entry_price = driver.find_elements(By.XPATH, '//*[@id="__APP"]/div[3]/div[2]/div/div/div[2]/div/div/div/div/div/div[2]/table/tbody/tr/td[3]')
        binance_market_price = driver.find_elements(By.XPATH, '//*[@id="__APP"]/div[3]/div[2]/div/div/div[2]/div/div/div/div/div/div[2]/table/tbody/tr/td[4]')
        binance_margin = driver.find_elements(By.XPATH, '//*[@id="__APP"]/div[3]/div[2]/div/div/div[2]/div/div/div/div/div/div[2]/table/tbody/tr/td[5]')
        binance_pnl_roe = driver.find_elements(By.XPATH, '//*[@id="__APP"]/div[3]/div[2]/div/div/div[2]/div/div/div/div/div/div[2]/table/tbody/tr/td[6]')
        for i in range(0, len(binance_symbols)):
            binance_symbols_text = binance_symbols[i].text.split('\n')[0]
            data = [binance_symbols_text, binance_positions[i].text,binance_size[i+1].text, binance_entry_price[i+1].text, binance_market_price[i+1].text, binance_margin[i+1].text, binance_pnl_roe[i+1].text]
            binance_data.append(data)
    except Exception as e:
        print(e)
        pass

    if len(binance_data) != 0:
        binance_data_df = pd.DataFrame(binance_data, columns=['symbol', 'position', "size",'entry_price', 'market_price', 'margin', 'Pnl_Roe'])
        print("==========바이넨스 데이터 입니다.==========")
        print(binance_data_df)
    else:
        print("[바이넨스] 데이터가 없는 유저입니다.")



    # 3. 바이겟 크롤링
    driver.get(bitget_url)
    wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="tab-order"]')))

    orders_btn = driver.find_element(By.XPATH, '//*[@id="tab-order"]')
    orders_btn.click()
    time.sleep(2)

    copy_trand_btn = driver.find_element(By.XPATH, '//*[@id="pane-order"]/div/div[1]/div/div/div/div[1]/a[2]/button')
    copy_trand_btn.click()

    bitget_data = []

    # 해당 요소까지 스크롤
    scroll_to_element = driver.find_element(By.XPATH, '//*[@id="pane-order"]/div/div[1]/div/div/div/div[1]/a[1]/button')
    driver.execute_script("arguments[0].scrollIntoView();", scroll_to_element)
    time.sleep(2)

    while True:
        bitget_name = driver.find_elements(By.XPATH, '//*[@id="pane-order"]/div/div[2]/div/div/div/ul/li/div/div/div/div[2]/span')
        bitget_side = driver.find_elements(By.XPATH, '//*[@id="pane-order"]/div/div[2]/div/div/div/ul/li/div/div/div/div[2]/div/span[1]/span[1]')
        bitget_position = driver.find_elements(By.XPATH, '//*[@id="pane-order"]/div/div[2]/div/div/div/ul/li/div/div/div/div[2]/div/span[1]/span[2]')
        bitget_entry_price = driver.find_elements(By.XPATH, '//*[@id="pane-order"]/div/div[2]/div/div/div/ul/li/div/span[1]/span[1]')
        bitget_date = driver.find_elements(By.XPATH, '//*[@id="pane-order"]/div/div[2]/div/div/div/ul/li/div/span[1]/span[2]')
        bitget_market_price = driver.find_elements(By.XPATH, '//*[@id="pane-order"]/div/div[2]/div/div/div/ul/li/div/span[2]/div[1]')
        bitget_roi = driver.find_elements(By.XPATH, '//*[@id="pane-order"]/div/div[2]/div/div/div/ul/li/div/span[3]')
        bitget_order_number = driver.find_elements(By.XPATH, '//*[@id="pane-order"]/div/div[2]/div/div/div/ul/li/div/span[4]/span')

        count = bitget_name
        for i in range(0, len(count)):
            try:
                data = [bitget_name[i].text, bitget_side[i].text, bitget_position[i].text,bitget_entry_price[i].text, bitget_date[i].text, bitget_market_price[i].text, bitget_roi[i].text, bitget_order_number[i].text]
            except StaleElementReferenceException:
                bitget_name = driver.find_elements(By.XPATH, '//*[@id="pane-order"]/div/div[2]/div/div/div/ul/li/div/div/div/div[2]/span')
                bitget_side = driver.find_elements(By.XPATH, '//*[@id="pane-order"]/div/div[2]/div/div/div/ul/li/div/div/div/div[2]/div/span[1]/span[1]')
                bitget_position = driver.find_elements(By.XPATH, '//*[@id="pane-order"]/div/div[2]/div/div/div/ul/li/div/div/div/div[2]/div/span[1]/span[2]')
                bitget_entry_price = driver.find_elements(By.XPATH, '//*[@id="pane-order"]/div/div[2]/div/div/div/ul/li/div/span[1]/span[1]')
                bitget_date = driver.find_elements(By.XPATH, '//*[@id="pane-order"]/div/div[2]/div/div/div/ul/li/div/span[1]/span[2]')
                bitget_market_price = driver.find_elements(By.XPATH, '//*[@id="pane-order"]/div/div[2]/div/div/div/ul/li/div/span[2]/div[1]')
                bitget_roi = driver.find_elements(By.XPATH, '//*[@id="pane-order"]/div/div[2]/div/div/div/ul/li/div/span[3]')
                bitget_order_number = driver.find_elements(By.XPATH, '//*[@id="pane-order"]/div/div[2]/div/div/div/ul/li/div/span[4]/span')
                data = [bitget_name[i].text, bitget_side[i].text, bitget_position[i].text,bitget_entry_price[i].text, bitget_date[i].text, bitget_market_price[i].text, bitget_roi[i].text, bitget_order_number[i].text]
            bitget_data.append(data)

        try:
            next_btn = driver.find_element(By.XPATH, '//*[@id="pane-order"]/div/div[2]/div/div/div/div[2]/button[2]')
        except:
            break

        if next_btn.is_enabled():
            next_btn.click()
        else:
            break

    if len(bitget_data) != 0:
        bitget_data_df = pd.DataFrame(bitget_data, columns=['symbol', 'side', 'position', 'entry_price', 'bitget_date', 'market_price', 'Roi', 'bitget_order_number'])
        print("===========[바이겟] 데이터 입니다.===========")
        print(bitget_data_df.head())
    else:
        print("[바이겟] 데이터가 없는 유저입니다.")

    driver.close()
    driver.quit()
