from web3 import Web3
from web3 import Account
from web3.exceptions import TransactionNotFound, Web3RPCError

from data.config import eth_rpc, ETH_SIGN_ABI
from colorama import Fore
from utils import read_json
import time
import logging


class Sign:
    SIGN_CONTRACT_ADDRESS = Web3.to_checksum_address(
        '0x32AA964746ba2be65C71fe4A5cB3c4a023cA3e20'
    )

    def __init__(self, proxy: str, private_key: str):
        self.proxy = proxy
        self.private_key = private_key.strip()

        self.web3 = Web3(Web3.HTTPProvider(
            eth_rpc,
            request_kwargs={'proxies': {'http': proxy, 'https': proxy}, 'timeout': 30}
        ))

        if not self.web3.is_connected():
            raise ConnectionError(f"Не удалось подключиться к RPC через прокси {proxy}")

        self.account = self.web3.eth.account.from_key(self.private_key)
        self.address = self.account.address

        self.contract = self.web3.eth.contract(
            address=self.SIGN_CONTRACT_ADDRESS,
            abi=read_json(ETH_SIGN_ABI)
        )

        print(f"[{self.address}] Подключён к SIGN через прокси {proxy}")

    def _get_balance(self) -> float:
        balance = self.web3.from_wei(self.web3.eth.get_balance(self.address), 'ether')
        print(f"Баланс: {balance:.6f} ETH")
        return balance

    def _estimate_gas(self) -> int:
        try:
            gas = self.contract.functions.pledge().estimate_gas({
                'from': self.address
            })
            gas = int(gas * 1.25)
            print(f"estimate_gas: {gas}")
            return gas
        except Exception as e:
            print(f"estimate_gas упал → ставлю дефолтный лимит: {e}")
            return 250_000

    def _get_gas_prices(self):
        block = self.web3.eth.get_block('latest')
        base_fee = block.baseFeePerGas

        
        max_priority = Web3.to_wei(2.5, 'gwei')          
        max_fee = base_fee * 2 + max_priority           

        print(f"baseFee: {Web3.from_wei(base_fee, 'gwei'):.2f} gwei | "
              f"maxFee: {Web3.from_wei(max_fee, 'gwei'):.2f} gwei | "
              f"priority: {Web3.from_wei(max_priority, 'gwei'):.2f} gwei")

        return max_fee, max_priority

    def pledge(self):
        print(f"\n[{self.address}] Начинаем pledge...")

        balance = self._get_balance()
        if balance < 0.001:
            print("Мало ETH на газ, пропускаем")
            return None

        nonce = self.web3.eth.get_transaction_count(self.address, 'pending')
        gas_limit = self._estimate_gas()
        max_fee, max_priority = self._get_gas_prices()

        
        try:
            tx = self.contract.functions.pledge().build_transaction({
                'chainId': 1,
                'nonce': nonce,
                'gas': gas_limit,
                'maxFeePerGas': max_fee,
                'maxPriorityFeePerGas': max_priority,
                'from': self.address
            })
        except Exception as e:
            print(f"Не удалось собрать tx: {e}")
            return None

        signed = self.web3.eth.account.sign_transaction(tx, self.private_key)
        try:
            tx_hash = self.web3.eth.send_raw_transaction(signed.raw_transaction)
            print(f"Транзакция отправлена! https://etherscan.io/tx/{tx_hash.hex()}")
            logging.info(f"{self.address} pledge tx: {tx_hash.hex()}")
            return tx_hash.hex()
        except Exception as e:
            print(f"Ошибка отправки: {e}")
            return None