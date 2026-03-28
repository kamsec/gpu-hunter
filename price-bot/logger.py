import logging
import time

def setup_logger():
    LOG_FILENAME = (f'logs/log-{time.strftime("%Y-%m-%d--%H-%M-%S", time.localtime())}')
    logger = logging.getLogger()  # root logger
    [logger.removeHandler(x) for x in logger.handlers[:]]
    logger.setLevel(logging.DEBUG)

    # TODO logging timezone - UTC everywhere or same as server, then set it to the same in all containers
    formatter = logging.Formatter("{asctime} {levelname:^8s} {message}", datefmt='%Y-%m-%d %H:%M:%S', style='{')

    file_handler = logging.FileHandler(LOG_FILENAME, delay=True)
    file_handler.setLevel(logging.DEBUG)
    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)

    stream_handler = logging.StreamHandler()
    stream_handler.setLevel(logging.INFO)
    stream_handler.setFormatter(formatter)
    logger.addHandler(stream_handler)

    return logger