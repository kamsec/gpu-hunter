
import os
import re
import sys
import logging
import threading
from copy import deepcopy
from datetime import datetime
import math

from bs4 import BeautifulSoup
log = logging.getLogger(__name__)

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from commons import GPU, parse_shop_data, main_shop_wrapper
from settings import chips, brands, headers

shop = 'rtveuroagd'
host = 'www.euro.com.pl'
base_url = f'https://{host}'
url = f'{base_url}/karty-graficzne,a1,typ-chipsetu!amd-radeon:nvidia-geforce-rtx,'\
    'strona-{page}.bhtml'


headers = deepcopy(headers)
headers['Host'] = host

remove_non_ascii = lambda x: re.sub(r'[^\x00-\x7F]', '', x)  # TODO

def parse_product_rtveuroagd(product_name, product_price, product_url, depth=0):
    if depth < 2:
        try:
            chip = max([chip for chip in chips if chip in product_name.lower().replace(' ', '')], key=len)  # longest match
            brand = product_name.split(' ')[0].lower()
            price = product_price.strip().split(',')[0].replace('zł', '').replace(' ', '')
            price = int(remove_non_ascii(price))  # '1\xa0859\xa0'
            url = f'{base_url}{product_url}'

            if chip not in chips: raise Exception(f'Unknown chip: {chip}')
            if brand not in brands: raise Exception(f'Unknown brand: {brand}')
            return chip, brand, price, url
        except Exception:
            depth +=1
            results = []
            for temp_name in [
                    product_name.replace('Radeon', 'Radeon RX')  # product_name sometimes misses RX
                ]:
                results.append(parse_product_rtveuroagd(temp_name, product_price, product_url, depth=depth))
            return next((result for result in results if any(result)), (None, None, None, None))
    else:
        return (None, None, None, None)

def parse_page_rtveuroagd(data, batch_timestamp):
    soup = BeautifulSoup(data, "html.parser")
    listing_container = soup.find("section", {'class':"product-list__section"})

    product_cards = listing_container.findAll('ems-euro-mobile-product-medium-box')

    parsed_gpus = []
    failed_gpus = []
    for product_card in product_cards:
        product_name = product_card.find('h4').text
        product_name = product_name.replace('bestseller', '')
        product_name = product_name.replace('Karta graficzna', '')
        product_name = product_name.strip()
        product_url = product_card.find('a')['href']
        product_price = product_card.find('div', {'data-test':"product-main-price"}).text

        chip, brand, price, url = parse_product_rtveuroagd(product_name, product_price, product_url)

        # shortening product name
        # product_name = product_name.replace('Karta graficzna ', '')
        if any((chip, brand, price, url)):
            gpu = GPU(chip, brand, shop, price, url, product_name, batch_timestamp)
            parsed_gpus.append(gpu)
        else:
            failed_gpus.append((product_name, product_price, product_url))
    return parsed_gpus, failed_gpus

def find_total_pages(data):
    vals = re.search('> (\d+) z (\d+) <\/span> produktów', data)
    on_page_gpus, expected_total_gpus = int(vals.group(1)), int(vals.group(2))
    return math.ceil(expected_total_gpus / on_page_gpus)

find_expected_total_gpus = lambda data: int(re.search('> (\d+) z (\d+) <\/span> produktów', data).group(2))

@main_shop_wrapper(shop=shop)
def main_rtveuroagd(batch_timestamp: datetime):
    parsed_gpus, failed_gpus = parse_shop_data(url, headers, batch_timestamp, find_total_pages, find_expected_total_gpus, parse_page_rtveuroagd, start_page=1)
    log.debug(f'Removing duplicates (only in {shop})')
    parsed_gpus = list(set(parsed_gpus))
    failed_gpus = list(set(failed_gpus))
    return parsed_gpus, failed_gpus

    # db.exec("INSERT INTO backend_price (product_id, brand_id, shop_id, price, full_name, url, timestamp) "\
    #     "VALUES (%s, %s, %s, %s, %s, %s, %s);",
    #     ("rtx3090", "msi", "rtveuroagd", "1201", "a", "b", "2023-01-01 00:01"), silent=False)

    # query = "INSERT INTO backend_price (product_id, brand_id, shop_id, price, full_name, url, timestamp) VALUES (%s, %s, %s, %s, %s, %s, %s)"
    # params = [tuple(gpu.__dict__.values()) for gpu in parsed_gpus]
    # db.executemany(query, params)
# from datetime import timezone
# main_rtveuroagd(datetime.strptime('2023-01-31--18-00-00', '%Y-%m-%d--%H-%M-%S').replace(tzinfo=timezone.utc))

