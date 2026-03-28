
import json
import time
import logging

from selenium.webdriver.remote.remote_connection import LOGGER
LOGGER.setLevel(logging.WARNING)  # disabling dumping every selenium http response body to logs

def setup_logger():
    LOG_FILENAME = (f'logs/log-{time.strftime("%Y-%m-%d--%H-%M-%S", time.localtime())}')
    logger = logging.getLogger()  # root logger
    [logger.removeHandler(x) for x in logger.handlers[:]]
    logger.setLevel(logging.DEBUG)

    # UTC everywhere
    formatter = logging.Formatter("{asctime} {levelname:^8s} {threadName:^11s} {message}", datefmt='%Y-%m-%d %H:%M:%S', style='{')

    file_handler = logging.FileHandler(LOG_FILENAME, delay=True)
    file_handler.setLevel(logging.DEBUG)
    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)

    stream_handler = logging.StreamHandler()
    stream_handler.setLevel(logging.INFO)
    stream_handler.setFormatter(formatter)
    logger.addHandler(stream_handler)

    return logger



with open('initial-data.json', 'r') as f:
    inital_data = json.load(f)

chips = [x["fields"]["chip"] for x in inital_data if x["model"] == "backend.product"]
brands = [x["fields"]["brand"] for x in inital_data if x["model"] == "backend.brand"]

headers = {
            # Firefox private mode
            'Host': '',  # add Host before sending request
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:108.0) Gecko/20100101 Firefox/108.0',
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

"""
xkom - requests
morele - requests
komputronik - selenium (totalPages is dynamic content)
mediaexpert - selenium (some dynamic content)
rtveuroagd - selenium (some anti bot things + dynamic content?)
sferis - selenium (totalPages is dynamic content)
"""



"""
rtv euro
len data ; 937826
len data ; 908566
len data ; 11874    - fake response
len data ; 11874    - fake response
len data ; 11874    - fake response
len data ; 870014
len data ; 607419

fake_response_threshold: len(data)=12000
"""
