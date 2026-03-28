


import os
import requests
from datetime import datetime
import psycopg2
from typing import Callable, List
import pathlib
import random


def use_requests():
    headers = {
                # Firefox private mode
                'Host': '',  # add Host before sending request
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:109.0) Gecko/20100101 Firefox/110.0',
                'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,*/*;q=0.8',
                'Accept-Language': 'en-GB,en;q=0.5',
                'Accept-Encoding': 'gzip, deflate, br',
                'DNT': '1',
                'Connection': 'keep-alive',
                'Upgrade-Insecure-Requests': '1',
                'Sec-Fetch-Dest': 'document',
                'Sec-Fetch-Mode': 'navigate',
                'Sec-Fetch-Site': 'none',
                'Sec-Fetch-User': '?1'
            }

    headers['Host'] = 'www.euro.com.pl'
    url = 'https://www.euro.com.pl/karty-graficzne,a1,typ-chipsetu!amd-radeon:nvidia-geforce-rtx,strona-1.bhtml'

    response = requests.get(url, headers=headers)
    print(response.content)
# use_requests()


def use_selenium():
    from selenium import webdriver
    from selenium.webdriver.firefox.firefox_profile import FirefoxProfile

    options = webdriver.FirefoxOptions()

    options.add_argument('--headless')
    # options.add_argument("--incognito")
    # options.add_argument("--nogpu")
    # options.add_argument("--disable-gpu")
    # options.add_argument("--window-size=1280,1280")
    # options.add_argument("--no-sandbox")
    # options.add_argument("--enable-javascript")
    # # options.add_experimental_option("excludeSwitches", ["enable-automation"])
    # # options.add_experimental_option('useAutomationExtension', False)
    # options.add_argument('--disable-blink-features=AutomationControlled')


    firefox_profile = FirefoxProfile()
    firefox_profile.set_preference("javascript.enabled", False)

    # useragents = [
    #     "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/111.0.0.0 Safari/537.36",
    #     "Mozilla/5.0 (Windows NT 10.0; WOW64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/111.0.0.0 Safari/537.36",
    #     "Mozilla/5.0 (Windows NT 10.0) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/111.0.0.0 Safari/537.36",
    #     "Mozilla/5.0 (Macintosh; Intel Mac OS X 13_2_1) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/111.0.0.0 Safari/537.36",
    #     "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/111.0.0.0 Safari/537.36",
    #     "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:110.0) Gecko/20100101 Firefox/110.0",
    #     "Mozilla/5.0 (Macintosh; Intel Mac OS X 13.2; rv:110.0) Gecko/20100101 Firefox/110.0",
    #     "Mozilla/5.0 (X11; Linux i686; rv:110.0) Gecko/20100101 Firefox/110.0",
    #     "Mozilla/5.0 (X11; Linux x86_64; rv:110.0) Gecko/20100101 Firefox/110.0",
    #     "Mozilla/5.0 (X11; Ubuntu; Linux i686; rv:110.0) Gecko/20100101 Firefox/110.0",
    #     "Mozilla/5.0 (X11; Ubuntu; Linux x86_64; rv:110.0) Gecko/20100101 Firefox/110.0",
    #     "Mozilla/5.0 (X11; Fedora; Linux x86_64; rv:110.0) Gecko/20100101 Firefox/110.0",
    #     "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:102.0) Gecko/20100101 Firefox/102.0",
    #     "Mozilla/5.0 (Macintosh; Intel Mac OS X 13.2; rv:102.0) Gecko/20100101 Firefox/102.0",
    #     "Mozilla/5.0 (X11; Linux i686; rv:102.0) Gecko/20100101 Firefox/102.0",
    #     "Mozilla/5.0 (Linux x86_64; rv:102.0) Gecko/20100101 Firefox/102.0",
    #     "Mozilla/5.0 (X11; Ubuntu; Linux i686; rv:102.0) Gecko/20100101 Firefox/102.0",
    #     "Mozilla/5.0 (X11; Ubuntu; Linux x86_64; rv:102.0) Gecko/20100101 Firefox/102.0",
    #     "Mozilla/5.0 (X11; Fedora; Linux x86_64; rv:102.0) Gecko/20100101 Firefox/102.0",
    #     "Mozilla/5.0 (Macintosh; Intel Mac OS X 13_2_1) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/16.3 Safari/605.1.15",
    #     "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/111.0.0.0 Safari/537.36 Edg/110.0.1587.69",
    #     "Mozilla/5.0 (Macintosh; Intel Mac OS X 13_2_1) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/111.0.0.0 Safari/537.36 Edg/110.0.1587.69"
    # ]
    # useragent = random.choice(useragents)
    # print(useragent)
    # firefox_profile.set_preference("general.useragent.override", 'Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:110.0) Gecko/20100101 Firefox/110.0')
    options.profile = firefox_profile
    driver = webdriver.Firefox(options=options, service_log_path=os.devnull)
    driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
    import time

    page = 1
    url = f'https://www.euro.com.pl/karty-graficzne,a1,typ-chipsetu!amd-radeon:nvidia-geforce-rtx,strona-{page}.bhtml'
    driver.get(url)

    data = driver.page_source

    with open(f'page-{page}.html', "w") as f:
        f.write(data)
        print(f'page-{page}.html - lines: {len(data.splitlines())}')

use_selenium()

# https://stackoverflow.com/questions/54271599/how-to-change-user-agent-for-firefox-webdriver-in-python



# https://www.mediaexpert.pl/komputery-i-tablety/podzespoly-komputerowe/karty-graficzne/model_geforce-rtx.radeon-rx?availability_name=Dostępny&=&page=2
# url = 'https://www.mediaexpert.pl'
# # url = 'https://www.morele.net'
# session = requests.Session()
# response = session.get(url, headers=headers)
# print(response)

