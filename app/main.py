from fastapi import FastAPI
from prometheus_client import Gauge, generate_latest
from fastapi.responses import PlainTextResponse
from .collector import collect_status
from .models import BitcoinStatus

app = FastAPI(title="bitcoin-network-poc")

block_height_gauge = Gauge("bitcoin_block_height", "Current Bitcoin block height")
mempool_size_gauge = Gauge("bitcoin_mempool_size", "Current mempool size")
fee_gauge = Gauge("bitcoin_estimated_fee", "Estimated fee rate")


@app.get("/status", response_model=BitcoinStatus)
def status():
    data = collect_status()

    block_height_gauge.set(data["block_height"])
    mempool_size_gauge.set(data["mempool_size"])
    fee_gauge.set(data["estimated_fee"])

    return data


@app.get("/metrics")
def metrics():
    return PlainTextResponse(generate_latest(), media_type="text/plain")

