from pydantic import BaseModel
from datetime import datetime


class BitcoinStatus(BaseModel):
    block_height: int
    mempool_size: int
    estimated_fee: int
    timestamp: datetime

