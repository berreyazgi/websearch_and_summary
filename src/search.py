from rich.errors import ConsoleError
from seleniumbase import Driver
import selenium.webdriver.common.by as By
from bs4 import BeautifulSoup


def search_google(driver: Driver, query: str):
    driver.uc_open_with_reconnect("https://www.google.com", reconnect_time=1)
    text_box = driver.find_element(by=By.By.CLASS_NAME, value="gLFyf") # google search box id
    text_box.send_keys(query)
    driver.implicitly_wait(0.1)
    text_box.submit()

    print("CURRENT URL: ", driver.current_url)
    return driver.current_url

def get_url(driver: Driver, index: int):
    html_source = driver.page_source
    # print("HTML SOURCE: ", html_source) # DEBUG
    soup = BeautifulSoup(html_source, "html.parser")
    url_list = soup.find_all("a", class_="zReHs") # zReHs is link's CSS class

    # print("url list: ", url_list) # DEBUG
    print("index = " + str(index))
    try:
        return url_list[index].get("href")
    except IndexError:
        ConsoleError("Index out of range")
        return ""

