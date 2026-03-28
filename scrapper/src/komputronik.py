
import os
import re
import sys
import json
import logging
import threading
from copy import deepcopy
from datetime import datetime

from bs4 import BeautifulSoup
log = logging.getLogger(__name__)

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from commons import GPU, parse_shop_data, main_shop_wrapper
from settings import chips, brands, headers


shop = 'komputronik'
host = 'www.komputronik.pl'
base_url = f'https://{host}'
url = f'{base_url}/category/1099/karty-graficzne.html'\
        '?a%5B114451%5D%5B%5D=130633&a%5B114451%5D%5B%5D=130637&a%5B114451%5D%5B%5D=148654&a%5B114451%5D%5B%5D=149799'\
        '&filter=1'\
        '&showBuyActiveOnly=1'\
        '&p={page}'

headers = deepcopy(headers)
headers['Host'] = host


def parse_product_komputronik(product_name, product_price, product_brand, product_url, depth=0):
    if depth < 2:
        try:
            chip = max([chip for chip in chips if chip in product_name.lower().replace(' ', '')], key=len)  # longest match
            brand = product_brand.replace(' ', '').lower()
            price = int(product_price)
            url = product_url

            if chip not in chips: raise Exception(f'Unknown chip: {chip}')
            if brand not in brands: raise Exception(f'Unknown brand: {brand}')
            return chip, brand, price, url
        except Exception:
            depth +=1
            results = []
            for temp_name in [
                    product_name.replace('Radeon1', 'Radeon RX'),
                    product_name.replace('Radeon', 'Radeon RX')
                ]:
                results.append(parse_product_komputronik(temp_name, product_price, product_brand, product_url, depth=depth))
            return next((result for result in results if any(result)), (None, None, None, None))
    else:
        return (None, None, None, None)

def parse_page_komputronik(data, batch_timestamp):
    soup = BeautifulSoup(data, "html.parser")

    listing_container_url = soup.find(id='products-list')
    product_cards_url = listing_container_url.findAll(attrs={'class':"tests-product-entry"})

    listing_container = re.search('(?s)(?<=impressions"\: ).+?(\}\s*\])', data).group(0)
    product_cards = json.loads(listing_container)

    parsed_gpus = []
    failed_gpus = []
    for product_card, product_card_url in zip(product_cards, product_cards_url):
        # href="https://www.komputronik.pl/product/725989/asus-geforce-rtx-3060-tuf-12gb-oc-v2-lhr.html"
        product_url = product_card_url.find('a', href=True)['href']

        product_name = product_card['name']
        product_price = product_card['price']
        product_brand = product_card['brand']
        chip, brand, price, url = parse_product_komputronik(product_name, product_price, product_brand, product_url)
        if any((chip, brand, price, url)):
            gpu = GPU(chip, brand, shop, price, url, product_name, batch_timestamp)
            parsed_gpus.append(gpu)
        else:
            failed_gpus.append((product_name, product_price, product_url))
    return parsed_gpus, failed_gpus

find_total_pages = lambda data: int(re.search('(?s)tests-pagination.+?flex items-end.+?>(\d+)', data).group(1))
find_expected_total_gpus = lambda data: int(re.search('(?s)tests-product-count.+?(\d+) produkt', data).group(1))

@main_shop_wrapper(shop=shop)
def main_komputronik(batch_timestamp: datetime):
    return parse_shop_data(url, headers, batch_timestamp, find_total_pages, find_expected_total_gpus, parse_page_komputronik, start_page=1)

    # db.exec("INSERT INTO backend_price (product_id, brand_id, shop_id, price, full_name, url, timestamp) "\
    #     "VALUES (%s, %s, %s, %s, %s, %s, %s);",
    #     ("rtx3090", "msi", "xkom", "1201", "a", "b", "2023-01-01 00:01"), silent=False)

    # query = "INSERT INTO backend_price (product_id, brand_id, shop_id, price, full_name, url, timestamp) VALUES (%s, %s, %s, %s, %s, %s, %s)"
    # params = [tuple(gpu.__dict__.values()) for gpu in parsed_gpus]
    # db.executemany(query, params)
# from datetime import timezone
# main_komputronik(datetime.strptime('2023-01-31--18-00-00', '%Y-%m-%d--%H-%M-%S').replace(tzinfo=timezone.utc))
