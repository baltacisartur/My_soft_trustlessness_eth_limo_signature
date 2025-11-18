from web3 import Web3
from eth_sign_task import Sign
from settings import COUNT_ACCOUNT
from utils import my_time_sleep, read_proxy_to_list, read_private_keys_to_list, title_text

from colorama import init, Fore
import logging
import random
import time
import os


os.makedirs("logs", exist_ok=True)
logging.basicConfig(
    level=logging.DEBUG,
    format='[%(asctime)s] %(levelname)s | %(message)s',
    filename='logs/main.log',
    filemode='a',
    encoding='utf-8',
    force=True
)

init(autoreset=True)


def get_key_proxy_pairs():
    private_keys = read_private_keys_to_list()
    proxies = read_proxy_to_list()

    if len(private_keys) != len(proxies):
        print(Fore.RED + f"Ошибка: приватников {len(private_keys)}, прокси {len(proxies)} — количество не совпадает!")
        logging.error(f"Несовпадение длины списков: keys={len(private_keys)}, proxies={len(proxies)}")
        exit()

    combined = list(zip(private_keys, proxies))
    random.shuffle(combined)
    return combined


def main():
    print(Fore.CYAN + title_text)
    print(Fore.YELLOW + "Запуск SIGN pledge модуля...\n")

    pairs = get_key_proxy = get_key_proxy_pairs()
    total = len(pairs)
    count_to_do = min(int(COUNT_ACCOUNT), total) if COUNT_ACCOUNT != "ALL" else total

    print(f"Будет обработано аккаунтов: {count_to_do} из {total}\n")

    for idx in range(count_to_do):
        private_key, proxy = pairs[idx]

        address = Web3.to_checksum_address(Web3().eth.account.from_key(private_key).address)
        print(Fore.MAGENTA + f"\n[{idx+1}/{count_to_do}] Аккаунт: {address}")
        print(Fore.BLUE + f"Прокси: {proxy}")

        try:
            signer = Sign(proxy=proxy, private_key=private_key)
            tx_hash = signer.pledge() 

            if tx_hash:
                print(Fore.GREEN + f"Успех! → https://etherscan.io/tx/{tx_hash}")
                logging.info(f"{address} | SUCCESS | {tx_hash}")
            else:
                print(Fore.RED + "Провал (транзакция не отправлена)")
                logging.warning(f"{address} | FAILED")

        except Exception as e:
            print(Fore.RED + f"Критическая ошибка: {e}")
            logging.error(f"{address} | EXCEPTION | {e}", exc_info=True)

    
        delay = my_time_sleep()
        print(Fore.CYAN + f"Ждём {delay} сек...\n")
        time.sleep(delay)

    print(Fore.GREEN + "\nВсе аккаунты обработаны. Soft is Finished!")


if __name__ == '__main__':
    main()