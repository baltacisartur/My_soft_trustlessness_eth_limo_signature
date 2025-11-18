import os
import sys
from pathlib import Path
from settings import ETH_RPC


if getattr(sys, 'frozen', False):
    ROOT_DIR = Path(sys.executable).parent.absolute()
else:
    ROOT_DIR = Path(__file__).parent.parent.absolute()

ABIS_DIR = os.path.join(ROOT_DIR, 'abis')

ETH_SIGN_ABI = os.path.join(ABIS_DIR, 'eth_sign.json')

eth_rpc = ETH_RPC