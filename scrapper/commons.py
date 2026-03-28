
import logging
import os
import pathlib
import random
import threading
import time

from datetime import datetime
from typing import Callable, List

import psycopg2
import requests

from selenium import webdriver
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.firefox.service import Service
from webdriver_manager.firefox import GeckoDriverManager


log = logging.getLogger(__name__)


class GPU:
    def __init__(self, chip, brand, shop, price, url, raw_name, timestamp) -> None:
        # Karta graficzna NVIDIA Gainward GeForce RTX 3060 Ghost 12GB GDDR6
        # Karta graficzna AMD MSI Radeon RX 6500 XT MECH 2X OC 4GB GDDR6
        self.chip = chip  # RTX 3090
        self.brand = brand  # MSI
        self.shop = shop  # xkom morele
        self.price = price  # 1649
        self.raw_name = raw_name  # MSI
        self.url = url
        self.timestamp = timestamp

    def __str__(self) -> str:
        return ''.join([f'{x}, ' for x in self.__dict__.values()])

    def __eq__(self, other):
        return self.raw_name == other.raw_name and \
               self.shop == other.shop and \
               self.price == other.price

    def __hash__(self) -> int:
        return hash(('raw_name', self.raw_name,
                     'shop', self.shop,
                     'price', self.price))

class Database:
    def __init__(self) -> None:
        self.host = os.getenv('POSTGRES_HOST')
        self.port = os.getenv('POSTGRES_PORT')
        self.db = os.getenv('POSTGRES_DB')
        self.user = os.getenv('POSTGRES_USER')
        self.password = os.getenv('POSTGRES_PASSWORD')
        self.connection_string = f"host={self.host} port={self.port} dbname={self.db} user={self.user} password={self.password}"

    def exec(self, query, params=None, silent=True):
        with psycopg2.connect(self.connection_string) as conn:
            with conn.cursor() as cur:
                # cur.execute("INSERT INTO backend_price (product_id, brand_id, shop_id, price, timestamp) VALUES (%s, %s, %s, %s, %s);", ("rtx3090", "msi", "xkom", "1201", "2023-01-01 00:01"))
                cur.execute(query, params)
                query_type = query.split(' ', 1)[0].lower()
                if query_type == 'select':
                    response = cur.fetchall()
                elif query_type in ['insert', 'delete', 'drop']:
                    conn.commit()
                    response = None
                else:
                    raise Exception(f'Query not implemented')
                if not silent:
                    log.debug(f'{query}, {params}')
                    log.debug(response)
                    log.debug(f'Rows affected: {cur.rowcount}')
        return {'data': response, 'rowcount': cur.rowcount}

    def executemany(self, query, params=None):
        with psycopg2.connect(self.connection_string) as conn:
            with conn.cursor() as cur:
                cur.executemany(query, params)
                conn.commit()
        return None




def configure_driver(headers):
    options = Options()
    options.add_argument('--headless')
    # rtveuroagd - fixed 'Wygląda na to, że obsługa języka JavaScript jest wyłączona w Twojej przeglądarce.'
    options.set_preference("javascript.enabled", False) if headers['Host'] in ['www.euro.com.pl'] else None
    # mediaexpert - fixed 'Please turn JavaScript on and reload the page.' and 'Please enable Cookies and reload the page.' during parsing second page
    options.set_preference("network.cookie.cookieBehavior", 2) if headers['Host'] in ['www.mediaexpert.pl'] else None
    driver = webdriver.Firefox(service=Service(GeckoDriverManager().install()), options=options, service_log_path=os.devnull)  # service_log_path=os.devnull
    # driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
    return driver

def proxy_wrap_url(formatted_url, proxy):
    if proxy == 'scrapingant':
        wrapped_url = f'https://api.scrapingant.com/v2/general?url={formatted_url}&x-api-key={os.getenv("SCRAPINGANT_PROXY_KEY")}'
    elif proxy == 'scraperapi':
        wrapped_url = f'http://api.scraperapi.com?url={formatted_url}&api_key={os.getenv("SCRAPERAPI_PROXY_KEY")}'
    else:
        raise Exception('Unknown wrapping service')
    return wrapped_url

def get_page(url, headers, batch_timestamp: datetime, page, driver):
    shop = headers['Host'].replace('www.', '') \
        .replace('.pl', '').replace('.net', '').replace('.com', '').replace('-', '')  # TODO: workaround to make proline work (its wthout wwww)
    timestamp_for_filename = batch_timestamp.strftime('%Y-%m-%d--%H-%M-%S')
    temp_file = f"data/{timestamp_for_filename}/{shop}/response-{shop}-{page}.txt"
    pathlib.Path(f"data/{timestamp_for_filename}/{shop}").mkdir(parents=True, exist_ok=True)
    if not os.path.exists(temp_file):
        log.debug(f'File not found: {temp_file} - sending http request')
        if headers['Host'] in ['REMOVED']:  # TODO I'm not using requests anymore, but keeping it for now
            response = requests.get(url.format(page=page), headers=headers)
            if response.status_code != 200:
                raise Exception('Error during GET request')
            with open(temp_file, "w") as f:
                if response.headers['content-encoding'] in ['br', 'gzip']:  # pip install brotli and requests will auto decompress it silently
                    data = response.text
                    f.write(data)
                    log.debug(f'{temp_file} saved')
                else:
                    raise Exception(f"Unsupported encoding: {response.headers['encoding']}")
        elif headers['Host'] in ['www.morele.net', 'www.x-kom.pl', 'proline.pl', 'www.komputronik.pl', 'www.mediaexpert.pl', 'www.euro.com.pl', 'www.sferis.pl', 'www.avans.pl']:
            max_retries = 3
            for retry_no in range(1, max_retries + 1):
                time.sleep(1 + random.random() * 3)
                formatted_url = url.format(page=page)
                # I have to use random proxy for these
                if os.getenv('ENVIRONMENT') == 'prod' and headers['Host'] in ['www.komputronik.pl', 'www.mediaexpert.pl']:
                    wrapped_url = proxy_wrap_url(formatted_url, 'scraperapi')  # 5000 queries / month
                    driver.get(wrapped_url)
                elif os.getenv('ENVIRONMENT') == 'prod' and headers['Host'] in ['www.x-kom.pl']:
                    wrapped_url = proxy_wrap_url(formatted_url, 'scrapingant')  # 1000 queries / month
                    driver.get(wrapped_url)
                else:
                    driver.get(formatted_url)
                data = driver.page_source
                if 'Please turn JavaScript on and reload the page.' in data:
                    log.debug(f'Request encountered Please turn JavaScript on and reload the page. Retrying {retry_no+1}/{max_retries+1} ')
                    continue
                else:
                    break
            with open(temp_file, "w") as f:
                f.write(data)
                log.debug(f'{temp_file} saved')
        else:
            raise Exception('Determine if site scrapping needs requests or Selenium')

    else:
        log.debug(f'Found file {temp_file}')
        with open(temp_file, 'r') as f:
            data = f.read()

    return data



def parse_shop_data(url,
                    headers,
                    batch_timestamp: datetime,
                    find_total_pages: Callable[[str], int],
                    find_expected_total_gpus: Callable[[str], int],
                    parse_page: Callable[[str], List],
                    start_page: int):
    log = logging.getLogger()
    log.debug(f'Getting page no. {start_page}')
    driver = configure_driver(headers)
    try:
        data = get_page(url, headers, batch_timestamp, page=start_page, driver=driver)
        total_pages = find_total_pages(data)
        expected_total_gpus = find_expected_total_gpus(data)
        parsed_gpus, failed_gpus = parse_page(data, batch_timestamp)  # 1st iteration with page=1 already done
        log.info(f'Parsed page no. {start_page}/{total_pages} \t parsed_gpus: {len(parsed_gpus)} \t failed_gpus: {len(failed_gpus)}')

        for i in range(1 + start_page, total_pages + start_page):
            log.debug(f'Getting page no. {i}')
            data = get_page(url, headers, batch_timestamp, page=i, driver=driver)
            new_page_gpus = parse_page(data, batch_timestamp)
            log.info(f'Parsed page no. {i}/{total_pages} \t parsed_gpus: {len(new_page_gpus[0])} \t failed_gpus: {len(new_page_gpus[1])}')
            parsed_gpus.extend(new_page_gpus[0])
            failed_gpus.extend(new_page_gpus[1])
    except Exception as e:
        driver.quit()
        raise e

    driver.quit()
    log.debug(f'\tSummary:')
    log.debug(f'expected_number_of_gpus: {expected_total_gpus}')
    log.debug(f'Successfully parsed: {len(parsed_gpus)}')
    fail_percentage = (expected_total_gpus - len(parsed_gpus)) * 100 / expected_total_gpus
    log.debug(f'Failed to parse (basing on expected): {expected_total_gpus - len(parsed_gpus)} ({fail_percentage:.2f})%')
    real_fail_percentage = len(failed_gpus) * 100 / (len(parsed_gpus) + len(failed_gpus))
    log.debug(f'Failed to parse (real): {len(failed_gpus)} ({real_fail_percentage:.2f})%')

    return parsed_gpus, failed_gpus


def main_shop_wrapper(shop):
    def inner_decorator(main_shop_func):  # the only way to allow arguments (shop) in decorators
        def wrapper(*args, **kwargs):
            threading.current_thread().name = shop
            log.info(f'Started scrapping {shop}')
            try:
                parsed_gpus, failed_gpus = main_shop_func(*args, **kwargs)
                if failed_gpus: log.debug('Failed to parse:')
                [log.debug(x) for x in failed_gpus]
                log.info(f'Finished scrapping {shop:11} \t Total parsed_gpus: {len(parsed_gpus):4} \t Total failed_gpus: {len(failed_gpus):4}')
            except Exception as e:
                log.exception(e)
                log.error(f'Error during scrapping {shop}. Exiting with empty lists')
                parsed_gpus, failed_gpus = [], []
            return parsed_gpus, failed_gpus
        return wrapper
    return inner_decorator


# TODO: all loose functions from here could be wrapped into Scrapper class, so e.g. driver would be self.driver, etc. leaving for later (or never)
