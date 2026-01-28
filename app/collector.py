import requests
from datetime import datetime
from .config import BLOCKSTREAM_API_BASE


def get_block_height():
    r = requests.get(f"{BLOCKSTREAM_API_BASE}/blocks/tip/height")
    r.raise_for_status()
    return int(r.text)


def get_mempool_size():
    r = requests.get(f"{BLOCKSTREAM_API_BASE}/mempool")
    r.raise_for_status()
    return r.json()["count"]


def get_fee_estimate():
    r = requests.get(f"{BLOCKSTREAM_API_BASE}/fee-estimates")
    r.raise_for_status()
    data = r.json()
    return int(data.get("6", 0))


def collect_status():
    return {
        "block_height": get_block_height(),
        "mempool_size": get_mempool_size(),
        "estimated_fee": get_fee_estimate(),
        "timestamp": datetime.utcnow()
    }

