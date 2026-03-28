
import os
import re
import logging
import sys
import threading
from copy import deepcopy
from datetime import datetime

from bs4 import BeautifulSoup
log = logging.getLogger(__name__)

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from commons import GPU, parse_shop_data, main_shop_wrapper
from settings import chips, brands, headers

shop = 'xkom'
host = 'www.x-kom.pl'
base_url = f'https://{host}'
url = f'{base_url}/g-5/c/345-karty-graficzne.html'\
        '?page={page}'\
        '&f1702-uklad-graficzny=244485-radeon-rx-6400'\
        '&f1702-uklad-graficzny=230560-radeon-rx-6500-xt'\
        '&f1702-uklad-graficzny=221408-radeon-rx-6600'\
        '&f1702-uklad-graficzny=214160-radeon-rx-6600-xt'\
        '&f1702-uklad-graficzny=246533-radeon-rx-6650-xt'\
        '&f1702-uklad-graficzny=251495-radeon-rx-6700'\
        '&f1702-uklad-graficzny=197037-radeon-rx-6700-xt'\
        '&f1702-uklad-graficzny=184838-radeon-rx-6800-xt'\
        '&f1702-uklad-graficzny=186916-radeon-rx-6900-xt'\
        '&f1702-uklad-graficzny=246712-radeon-rx-6950-xt'\
        '&f1702-uklad-graficzny=269126-radeon-rx-7900-xt'\
        '&f1702-uklad-graficzny=269116-radeon-rx-7900-xtx'\
        '&f1702-uklad-graficzny=231180-geforce-rtx-3050'\
        '&f1702-uklad-graficzny=191561-geforce-rtx-3060'\
        '&f1702-uklad-graficzny=186579-geforce-rtx-3060-ti'\
        '&f1702-uklad-graficzny=178141-geforce-rtx-3070'\
        '&f1702-uklad-graficzny=204758-geforce-rtx-3070-ti'\
        '&f1702-uklad-graficzny=241524-geforce-rtx-3090-ti'\
        '&f1702-uklad-graficzny=282085-geforce-rtx-4060-ti'\
        '&f1702-uklad-graficzny=279626-geforce-rtx-4070'\
        '&f1702-uklad-graficzny=270832-geforce-rtx-4070-ti'\
        '&f1702-uklad-graficzny=261756-geforce-rtx-4080'\
        '&f1702-uklad-graficzny=260164-geforce-rtx-4090'

headers = deepcopy(headers)
headers['Host'] = host


def parse_product_xkom(product_name, product_price, product_url, depth=0):
    if depth < 2:
        try:
            chip = max([chip for chip in chips if chip in product_name.lower().replace(' ', '')], key=len)  # longest match
            brand = product_name.split(' ')[3].lower()
            price = int(product_price.split(',')[0].replace(' ', ''))
            url = f'{base_url}{product_url}'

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
                results.append(parse_product_xkom(temp_name, product_price, product_url, depth=depth))
            return next((result for result in results if any(result)), (None, None, None, None))
    else:
        return (None, None, None, None)

def parse_page_xkom(data, batch_timestamp):
    soup = BeautifulSoup(data, "html.parser")
    listing_container = soup.find(id='listing-container')
    product_cards = listing_container.findAll(attrs={'data-name':"productCard"})
    parsed_gpus = []
    failed_gpus = []
    for product_card in product_cards:
        # href="/p/633465-karta-graficzna-nvidia-gainward-geforce-rtx-3060-ghost-12gb-gddr6.html"
        product_url = product_card.find('a', href=True)['href']
        product_name = product_card.find('h3').attrs['title']
        product_price = product_card.find(attrs={'data-name':"productPrice"}).contents[0]

        chip, brand, price, url = parse_product_xkom(product_name, product_price, product_url)

        # shortening product name
        product_name = product_name.replace('Karta graficzna ', '')
        if any((chip, brand, price, url)):
            gpu = GPU(chip, brand, shop, price, url, product_name, batch_timestamp)
            parsed_gpus.append(gpu)
        else:
            failed_gpus.append((product_name, product_price, product_url))
    return parsed_gpus, failed_gpus

find_total_pages = lambda data: int(re.search('"totalPages":(\d+)', data).group(1))
find_expected_total_gpus = lambda data: int(re.search('1-30 z (\d+)', data).group(1))  # it doesnt always work? probably page rendering too long and proxy timeout ruins it

@main_shop_wrapper(shop=shop)
def main_xkom(batch_timestamp: datetime):
    return parse_shop_data(url, headers, batch_timestamp, find_total_pages, find_expected_total_gpus, parse_page_xkom, start_page=1)

    # db.exec("INSERT INTO backend_price (product_id, brand_id, shop_id, price, full_name, url, timestamp) "\
    #     "VALUES (%s, %s, %s, %s, %s, %s, %s);",
    #     ("rtx3090", "msi", "xkom", "1201", "a", "b", "2023-01-01 00:01"), silent=False)

    # query = "INSERT INTO backend_price (product_id, brand_id, shop_id, price, full_name, url, timestamp) VALUES (%s, %s, %s, %s, %s, %s, %s)"
    # params = [tuple(gpu.__dict__.values()) for gpu in parsed_gpus]
    # db.executemany(query, params)

