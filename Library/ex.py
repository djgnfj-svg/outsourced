import time

from selenium import webdriver
from bs4 import BeautifulSoup

def selenium_test(url):
    # Set up Selenium with headless Chrome
    options = webdriver.ChromeOptions()
    options.add_argument('--headless')
    driver = webdriver.Chrome(options=options)

    # Load the page and wait for it to fully load
    driver.get(url)
    time.sleep(3)  # Adjust sleep time based on your network speed and page load time

    # Parse the page source with BeautifulSoup
    soup = BeautifulSoup(driver.page_source, 'html.parser')
    request_temp = soup.find_all(class_='css-x6apz0 e1v88wzn0')
    
    for i in request_temp:
        try:
            d_day = i.find(class_='css-1n765vq enx0ps80').text.replace('\n', '')
        except:
            d_day = i.find(class_='css-2ampnx ejponqt27').text.replace('\n', '')
        title = i.find(class_='css-1q80eb6 ejponqt27').text.replace('\n', '')
        category = i.find(class_='css-j2at52 e1v88wzn4').text.replace('\n', '')
        content = i.find(class_='css-kc1o66 ejponqt27').text.replace('\n', '')
        plan = i.find(class_='css-171z5ty e1v88wzn2').text.replace('\n', '')
        apply = i.find(class_='css-ky2v1q ejponqt27').text.replace('\n', '')
        budget = i.find(class_='css-1w4fl3s ejponqt27').text.replace('\n', '')

        print(f"{d_day[:20]:<20} | {title[:20]:<20} | {category[:20]:<20} | {content[:20]:<20} | {plan[:20]:<20} | {apply[:20]:<20} | {budget[:20]:<20}")

def main():
    url = 'https://kmong.com/custom-project/requests'
    
    print("Testing with Selenium:")
    selenium_test(url)


if __name__ == "__main__":
    main()
