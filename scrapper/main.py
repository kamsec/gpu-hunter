import os
import shutil
import requests

from datetime import datetime, timedelta, timezone
from random import randint
from time import sleep

from src.xkom import main_xkom
from src.morele import main_morele
from src.komputronik import main_komputronik
from src.mediaexpert import main_mediaexpert
from src.rtveuroagd import main_rtveuroagd
from src.sferis import main_sferis
from src.proline import main_proline
from src.avans import main_avans

from commons import Database
from settings import setup_logger
from concurrent.futures import ThreadPoolExecutor
from webdriver_manager.firefox import GeckoDriverManager

# todo add long response handling - set max timeout or something

def main():
    # makes sure driver is installed, during first run it cannot be run concurrently
    GeckoDriverManager().install()

    log = setup_logger()

    PRICE_BOT_PORT = os.getenv('PRICE_BOT_PORT')
    PRICE_BOT_HOSTNAME = os.getenv('PRICE_BOT_HOSTNAME')

    if os.getenv('ENVIRONMENT') == 'dev':
        max_workers = 6
    elif os.getenv('ENVIRONMENT') == 'prod':
        max_workers = 1
        random_delay = randint(1, 180)
        log.info(f'random_delay turned on in prod. Sleeping for {random_delay} seconds...')
        sleep(random_delay)
    else:
        raise Exception("Unknown value in ENVIRONMENT variable, or it doesn't exist")

    db = Database()
    current_batch_timestamp = datetime.now(timezone.utc).replace(microsecond=0) #  TODO toggle to have real effect
    # current_batch_timestamp = datetime.strptime('2023-07-01--18-00-00', '%Y-%m-%d--%H-%M-%S').replace(tzinfo=timezone.utc)
    log.info(f'Starting main function. current_batch_timestamp: {current_batch_timestamp}')

    log.info(f'Checking records in backend_price.')
    response = db.exec('select timestamp from backend_price ORDER BY timestamp DESC LIMIT 1;')
    if response['rowcount'] == 0:
        # backend_price table is empty, we set some old value as last_batch_timestamp
        last_batch_timestamp = datetime.strptime('2000-01-01--00-00-00', '%Y-%m-%d--%H-%M-%S').replace(tzinfo=timezone.utc)
        log.info(f'No records in backend_price table. Setting last_batch_timestamp: {last_batch_timestamp}')
    else:
        last_batch_timestamp = response['data'][0][0]
        log.info(f'Found records in backend_price table. last_batch_timestamp: {last_batch_timestamp}')

    timestamps_difference = current_batch_timestamp - last_batch_timestamp
    log.info(f'Time passed since last update: timestamps_difference: {timestamps_difference}')
    if timestamps_difference > timedelta(hours=1):  # TODO or True
        log.info('Enough time passed since last update. Running.')
        with ThreadPoolExecutor(max_workers=max_workers) as executor:
            futures = [
                executor.submit(main_avans, current_batch_timestamp),
                executor.submit(main_rtveuroagd, current_batch_timestamp),
                executor.submit(main_xkom, current_batch_timestamp),  # works for scraperant only (probably rendering requires too much time for scraperapi)
                executor.submit(main_morele, current_batch_timestamp),
                executor.submit(main_komputronik, current_batch_timestamp),  # works for scraperant, scraperapi (using scraperapi)
                executor.submit(main_mediaexpert, current_batch_timestamp),  # works for scraperant, scraperapi (using scraperapi)
                executor.submit(main_sferis, current_batch_timestamp),
                executor.submit(main_proline, current_batch_timestamp),
            ]
            parsed_and_failed_gpus = [x.result() for x in futures]
        parsed_gpus, failed_gpus = map(list, zip(*parsed_and_failed_gpus))  # list of tuples -> two lists

        total_parsed_gpus = sum([len(gpus_from_shop) for gpus_from_shop in parsed_gpus])
        total_failed_gpus = sum([len(failed_gpus_from_shop) for failed_gpus_from_shop in failed_gpus])
        log.info(f'Total parsed_gpus: {total_parsed_gpus:4} \t Total failed_gpus: {total_failed_gpus:4}')

        log.info(f'Inserting {total_parsed_gpus} records into backend_price')
        for gpus_from_shop in parsed_gpus:
            query = "INSERT INTO backend_price (product_id, brand_id, shop_id, price, full_name, url, timestamp) VALUES (%s, %s, %s, %s, %s, %s, %s)"
            params = [tuple(gpu.__dict__.values()) for gpu in gpus_from_shop]
            db.executemany(query, params)

        log.info(f'Deleting records from backend_price older than 31 days')
        db.exec(f"delete from backend_price where timestamp < NOW() - INTERVAL '31 days'")

        price_bot_trigger_url = f'http://{PRICE_BOT_HOSTNAME}:{PRICE_BOT_PORT}/trigger'
        response = requests.post(price_bot_trigger_url)
        log.info(f'Sent request to price-bot {price_bot_trigger_url} - response {response.status_code}')

        if total_parsed_gpus > 300: # if all shops work, its like 1500 gpus, assuming 800 is good enough to consider run as success
            # after 6 months some pages modified, some things not work anymore, changing 800 to 300
            log.info(f'Deleting data from backend_daily_lowest_price for latest timestamp in order to insert updated ones')
            db.exec(f"DELETE FROM backend_daily_lowest_price WHERE DATE(timestamp) = '{datetime.strftime(current_batch_timestamp, '%Y-%m-%d')}'")
            # warning this might result in weird behaviour around 00:00 (timezones), but shouldnt be too bad for 3 updates daily

            with open('update_daily_lowest_price.sql', 'r') as f:
                # TODO manully changed it
                # it was done before I changed backend_prices
                # table to have multi timestamps
                # it needs fix!!!
                # where was adhoc fix, make sure it works in edge cases
                log.info('Updating daily_lowest_price')
                update_daily_lowest_price_query = f.read()
                db.exec(update_daily_lowest_price_query.format(param1=datetime.strftime(current_batch_timestamp, '%Y-%m-%d %H:%M:%S')))
        else:
            log.info('Current run did not have 800 parsed GPUs. Something might be wrong, skipping daily_lowest_price update ')
    else:
        log.info('Not enough time passed since last update. Aborting.')

    log.info('Removing data older than 4 weeks.')
    data_directory = 'data/'
    data_folders = [d for d in os.listdir(data_directory)]
    current_batch_timestamp = datetime.now(tz=None).replace(microsecond=0)
    data_folders_to_remove = [d for d in data_folders if current_batch_timestamp - datetime.strptime(d, '%Y-%m-%d--%H-%M-%S') > timedelta(weeks=4)]
    data_folders_to_remove = [os.path.join(data_directory, d) for d in data_folders_to_remove]
    for data_folder in data_folders_to_remove:
        shutil.rmtree(data_folder)


main()


