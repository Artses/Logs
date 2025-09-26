import logging
import time

logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(levelname)s - %(message)s',
    filename='/var/log/logs.log'
    )

while True:
    logging.debug('Esta é uma mensagem de debug.')
    time.sleep(2)
    logging.info('Esta é uma mensagem informativa.')
    time.sleep(1)
    logging.warning('Esta é uma mensagem de aviso.')
    time.sleep(0.5)
    logging.error('Esta é uma mensagem de erro.')
    time.sleep(7)
    logging.critical('Esta é uma mensagem crítica.')
    time.sleep(4)