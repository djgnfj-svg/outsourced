from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from login import lotte_log
from util import _custom_sleep

def _sale_price(driver: webdriver.Chrome, L_normal_price: int):
    soup3 = BeautifulSoup(driver.page_source, 'html.parser')
    items = soup3.find_all('dt', class_='pd-priceAddDiscount__listItem')
    L_sale_price = None
    if items:
        for i in items:
            if "주문할인" in i.text:
                try:
                    L_sale = i.find('span').text
                except AttributeError:
                    L_sale = None
                    break
                L_sale_price = int(L_sale.replace('원', '').replace(',', ''))
                break
    if L_sale_price == None and soup3.select_one('#stickyTopParent > div.productDetailTop > section.pd-priceAddDiscount > div > dl.pd-priceAddDiscount__list.type2 > dt > span'):
        try:
            L_sale_price = driver.find_element(By.XPATH, '//*[@id="stickyTopParent"]/div[2]/section[4]/div/dl[2]/dt/span').text
        except NoSuchElementException:
            L_sale_price = driver.find_element(By.CSS_SELECTOR, '#stickyTopParent > div.productDetailTop > section.pd-price > div > dl > dd > strong').text
        L_sale_price = int(L_sale_price.replace('원', '').replace(',', '').replace('판매가', ''))

    elif L_sale_price == None and soup3.find('dd', class_='pd-price__info--benefitPrice'):
        L_sale_price = driver.find_element(By.CLASS_NAME, 'pd-price__info--benefitPrice').find_element(By.CLASS_NAME, 'pd-price__info--number').text
        L_sale_price = int(L_sale_price.replace('원', '').replace(',', ''))
    elif L_sale_price == None:
        #쿠폰가가 없을떄
        for i in soup3.find_all('strong', class_='pd-price__info--number'):
            if "판매" in i.text:
                L_sale_price = int(i.text.replace('원', '').replace(',', '').replace('판매가', ''))
                break
        else:
            L_sale_price = None
    if int(L_normal_price) == L_sale_price:
        L_sale_price = None
    return L_sale_price

def lotte(driver: webdriver.Chrome, lotte_urls):
    try :
        lotte_rtn = []
        lotte_log(driver)
        for url in lotte_urls:
            if url is None:
                lotte_rtn.append([None, None])
                continue
            if 'lotteon' not in url:
                lotte_rtn.append([None, None])
                continue
            driver.get(url)
            _custom_sleep(2,3)

            soup = BeautifulSoup(driver.page_source, 'html.parser')
            title_error = soup.find_all(class_='titleError')     
            if title_error:
                lotte_rtn.append(['품절', '품절'])
                continue   
            try :
                L_normal_price = driver.find_element(By.CLASS_NAME, 'pd-price__info--number.originPrice').text
                L_normal_price = L_normal_price.split('\n')[1]
                L_normal_price = L_normal_price.replace(',', '')
            except NoSuchElementException:
                L_normal_price = driver.find_element(By.CLASS_NAME, 'pd-price__info--number').text
                L_normal_price = L_normal_price.split('\n')[1]
                L_normal_price = L_normal_price.replace(',', '').replace('원', '')
            

            # driver.find_element(By.XPATH, '//*[@id="stickyTopParent"]/div[2]/section[3]/div/button').click()
            _custom_sleep()
            print("Test1")
            if soup.find('button', class_='pd-priceCouponBtn__item'):
                element = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.CLASS_NAME, 'pd-priceCouponBtn__item')))
                print("Test2")
                element.click()
                _custom_sleep()
                try:
                    text = driver.find_element(By.XPATH, '//*[@id="promSuggestTxt"]').text
                    if "완료" in text:
                        pass
                    else:
                        wait = WebDriverWait(driver, 10)  # 10초 동안 대기
                        print("Test3")
                        _custom_sleep(2,3)
                        element = wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="modals-container"]/div/div/div[2]/div/h2/div/div[2]/div')))
                        element.click()
                        print("Test4")
                        _custom_sleep()
                        soup3 = BeautifulSoup(driver.page_source, 'html.parser')
                        temp = soup3.select_one('#modals-container > div:nth-child(2) > div > div.v--modal-box.popRound.small > div > div.fixingBtn > div > button:nth-child(1) > span')
                        if temp:
                            element = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="modals-container"]/div[2]/div/div[2]/div/div[2]/div/button[1]/span')))
                            element.click()
                            _custom_sleep()
                except NoSuchElementException:
                    pass
                #쿠폰적용 완료버튼
                driver.find_element(By.XPATH, '//*[@id="modals-container"]/div/div/div[2]/div/div[3]/div/button').click()
                _custom_sleep()
            # 할인가
            L_sale_price = _sale_price(driver, L_normal_price)
            lotte_rtn.append([int(L_normal_price), L_sale_price])
    except Exception as e:
        return {"error": e, "lotte_rtn": lotte_rtn}
    return lotte_rtn