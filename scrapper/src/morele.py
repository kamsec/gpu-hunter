
import os
import re
import logging
import threading
import sys
from copy import deepcopy
from datetime import datetime

from bs4 import BeautifulSoup
log = logging.getLogger(__name__)

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from commons import GPU, parse_shop_data, main_shop_wrapper
from settings import chips, brands, headers

shop = 'morele'
host = 'www.morele.net'
base_url = 'https://www.morele.net'
url = ('https://www.morele.net/kategoria/karty-graficzne-12/,,,,,,,,0,,,,8143'
    'O1967000'  # RTX 3050
    '.1760879'  # RTX 3060
    '.1728675'  # RTX 3060 Ti
    '.1689348'  # RTX 3070
    '.1827217'  # RTX 3070 Ti
    '.1689340'  # RTX 3080
    '.1827334'  # RTX 3080 Ti
    '.1689334'  # RTX 3090
    '.2027819'  # RTX 3090 Ti
    '.2161293'  # RTX 4060 Ti
    '.2073327'  # RTX 4070
    '.2146397'  # RTX 4070 Ti
    '.2073326'  # RTX 4080
    '.2073322'  # RTX 4090
    '.2059456'  # RX 6400
    '.1960657'  # RX 6500 XT
    '.1887631'  # RX 6600
    '.1855310'  # RX 6600 XT
    '.2064052'  # RX 6650 XT
    '.2110583'  # RX 6700  # weird, doesnt work without category
    '.1777802'  # RX 6700 XT
    '.2064060'  # RX 6750 XT
    '.1716752'  # RX 6800
    '.1716762'  # RX 6800 XT
    '.1731132'  # RX 6900 XT
    '.2106654'  # RX 6950 XT  # weird, doesnt work without category
    '.2161620'  # RX 7600  # weird, doesnt work without category
    '.2140515'  # RX 7900 XT
    '.2140484'  # RX 7900 XTX
    '/{page}/?noi')

headers = deepcopy(headers)
headers['Host'] = host


def parse_product_morele(product_name, product_brand, product_price, product_url, depth=0):
    if depth < 2:
        try:
            brand = product_brand.replace(' ', '').lower()
            price = int(product_price.split('.')[0])
            url = f'{base_url}{product_url}'
            chip = max([chip for chip in chips if chip in product_name.lower().replace(' ', '')], key=len)  # longest match
            if chip not in chips: raise Exception(f'Unknown chip {chip}')
            if brand not in brands: raise Exception(f'Unknown brand {brand}')
            return chip, brand, price, url
        except Exception:
            depth +=1
            results = []
            for temp_name in [
                    product_name.replace('Radeon1', 'Radeon RX'),
                    product_name.replace('Radeon', 'Radeon RX')
                ]:
                results.append(parse_product_morele(temp_name, product_brand, product_price, product_url, depth=depth))
            return next((result for result in results if any(result)), (None, None, None, None))
    else:
        return (None, None, None, None)

def parse_page_morele(data, batch_timestamp):
    soup = BeautifulSoup(data, "html.parser")
    listing_container = soup.find("div", {"class": "cat-list-products"})
    product_cards = listing_container.findAll("div", {'class':"cat-product card"})
    parsed_gpus = []
    failed_gpus = []
    for product_card in product_cards:
        product_name = product_card.attrs['data-product-name']
        product_brand = product_card.attrs['data-product-brand']
        product_price = product_card.attrs['data-product-price']
        product_url = product_card.find("a", {"class": "productLink"}).attrs['href']

        chip, brand, price, url = parse_product_morele(product_name, product_brand, product_price, product_url)

        # shortening product name
        product_name = product_name.replace('Karta graficzna ', '')
        product_name = product_name.split(' (', 1)[0]
        if any((chip, brand, price, url)):
            gpu = GPU(chip, brand, shop, price, url, product_name, batch_timestamp)
            parsed_gpus.append(gpu)
        else:
            failed_gpus.append((product_name, product_brand, product_price, product_url))
    return parsed_gpus, failed_gpus

find_total_pages = lambda data: int(re.search('data-max-page="(\d+)"', data).group(1))
find_expected_total_gpus = lambda data: int(re.search('<span data-watch-html="productCountFiltered">(\d+)<\/span>', data).group(1))

@main_shop_wrapper(shop=shop)
def main_morele(batch_timestamp: datetime):
    return parse_shop_data(url, headers, batch_timestamp, find_total_pages, find_expected_total_gpus, parse_page_morele, start_page=1)

    # db.exec("INSERT INTO backend_price (product_id, brand_id, shop_id, price, full_name, url, timestamp) "\
    #     "VALUES (%s, %s, %s, %s, %s, %s, %s);",
    #     ("rtx3090", "msi", "xkom", "1201", "a", "b", "2023-01-01 00:01"), silent=False)

    # query = "INSERT INTO backend_price (product_id, brand_id, shop_id, price, full_name, url, timestamp) VALUES (%s, %s, %s, %s, %s, %s, %s)"
    # params = [tuple(gpu.__dict__.values()) for gpu in parsed_gpus]
    # db.executemany(query, params)

# from datetime import datetime, timedelta, timezone
# main_morele(datetime.strptime('2023-01-31--18-00-00', '%Y-%m-%d--%H-%M-%S').replace(tzinfo=timezone.utc))
