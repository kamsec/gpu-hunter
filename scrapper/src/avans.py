
import os
import re
import sys
import logging
import threading
from copy import deepcopy
from datetime import datetime

from bs4 import BeautifulSoup
log = logging.getLogger(__name__)

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from commons import GPU, parse_shop_data, main_shop_wrapper
from settings import chips, brands, headers

shop = 'avans'
host = 'www.avans.pl'
base_url = f'https://{host}'
url = (f'{base_url}/komputery-i-tablety/podzespoly-komputerowe/karty-graficzne/model_geforce-rtx,radeon-rx?limit=50'\
    '&page={page}')

headers = deepcopy(headers)
headers['Host'] = host


def parse_product_avans(product_name, product_price, product_url, depth=0):
    if depth < 2:
        try:
            chip = max([chip for chip in chips if chip in product_name.lower().replace(' ', '')], key=len)  # longest match
            brand = max([brand for brand in brands if brand in product_name.lower().replace(' ', '')], key=len)  # longest match
            price = int(product_price)
            url = f'{base_url}{product_url}'
            if chip not in chips: raise Exception(f'Unknown chip {chip}')
            if brand not in brands: raise Exception(f'Unknown brand {brand}')
            return chip, brand, price, url
        except Exception:
            depth +=1
            results = []
            for temp_name in [
                    product_name.replace('Radeon1', 'Radeon RX'),  # TODO: placeholder, second exception case
                    product_name.replace('Radeon', 'Radeon RX')  # product_name sometimes misses RX
                ]:
                results.append(parse_product_avans(temp_name, product_price, product_url, depth=depth))
            return next((result for result in results if any(result)), (None, None, None, None))
    else:
        return (None, None, None, None)

def parse_page_avans(data, batch_timestamp):
    soup = BeautifulSoup(data, "html.parser")
    listing_container = soup.find("div", {"class": "c-grid"})

    product_cards = listing_container.findAll("div", {'class':"c-offerBox"})
    # exception - filtering out unavailable ones
    product_cards = [x for x in product_cards if not x.find("div", {"class": "c-availabilityNotification"})]

    parsed_gpus = []
    failed_gpus = []
    for product_card in product_cards:
        product_name = product_card.find("div", {"class": "c-offerBox_data"}).text
        product_name = product_name.strip()
        product_url = product_card.find("div", {"class": "c-offerBox_data"}).find('a')['href']
        product_price = product_card.find("div", {"class": "c-offerBox_price"}).find('span', {"class": "a-price_price"}).text

        # print(product_name, product_url, product_price)
        chip, brand, price, url = parse_product_avans(product_name, product_price, product_url)

        # shortening product name
        product_name = product_name.replace('Karta graficzna ', '')
        if any((chip, brand, price, url)):
            gpu = GPU(chip, brand, shop, price, url, product_name, batch_timestamp)
            parsed_gpus.append(gpu)
        else:
            failed_gpus.append((product_name, product_price, product_url))
    return parsed_gpus, failed_gpus

find_total_pages = lambda data: int(re.search('<span class="is-total">\s+(\d+)\s+<\/span>', data).group(1))
find_expected_total_gpus = lambda data: 99999  # TODO: unknown


@main_shop_wrapper(shop=shop)
def main_avans(batch_timestamp: datetime):
    return parse_shop_data(url, headers, batch_timestamp, find_total_pages, find_expected_total_gpus, parse_page_avans, start_page=1)

    # db.exec("INSERT INTO backend_price (product_id, brand_id, shop_id, price, full_name, url, timestamp) "\
    #     "VALUES (%s, %s, %s, %s, %s, %s, %s);",
    #     ("rtx3090", "msi", "xkom", "1201", "a", "b", "2023-01-01 00:01"), silent=False)

    # query = "INSERT INTO backend_price (product_id, brand_id, shop_id, price, full_name, url, timestamp) VALUES (%s, %s, %s, %s, %s, %s, %s)"
    # params = [tuple(gpu.__dict__.values()) for gpu in parsed_gpus]
    # db.executemany(query, params)

# from datetime import datetime, timedelta, timezone
# main_avans(datetime.strptime('2023-01-31--18-00-00', '%Y-%m-%d--%H-%M-%S').replace(tzinfo=timezone.utc))
