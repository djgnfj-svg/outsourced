
from bs4 import BeautifulSoup

def get_yahoo_title_content(driver):
    soup = BeautifulSoup(driver.page_source, 'html.parser')

    title = soup.find("h1", class_=["sc-fnebDD", "bAGyCr"])
    content = soup.find('p', class_ = ["sc-ksXiki", "dXXEDb","yjSlinkDirectlink","highLightSearchTarget"])

    for unwanted in content.findAll('a'):
        unwanted.decompose()
        
    title = title.text
    content = content.text
    return title, content