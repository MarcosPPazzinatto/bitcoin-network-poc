# bitcoin-network-poc

A lightweight Proof of Concept written in Python to observe basic Bitcoin network metrics and expose them via REST and Prometheus.

This project focuses on infrastructure-style observability rather than trading or wallet management.

---

## Features

- Collects Bitcoin network data from a public API
- Exposes a REST endpoint for current status
- Exposes Prometheus-compatible metrics
- Docker-ready
- Simple and extensible architecture

---

## Architecture

Collector -> Normalizer -> API / Metrics


---

## Metrics

Currently exposed:

- Block height
- Mempool size
- Estimated fee rate

---

## Endpoints

### Status

GET /status


Returns:

```
{
  "block_height": 832000,
  "mempool_size": 12543,
  "estimated_fee": 18,
  "timestamp": "2026-01-27T10:00:00Z"
}

```

## Prometheus Metrics

GET /metrics

Example:

```
bitcoin_block_height
bitcoin_mempool_size
bitcoin_estimated_fee
```
## Running locally
### Install dependencies
```
pip install -r requirements.txt
```
### Start the API
```
uvicorn app.main:app --reload
```
### Access:
```
API: http://localhost:8000/status
Metrics: http://localhost:8000/metrics
```

## Docker

### Build:
```
docker build -t bitcoin-network-poc .
```
### Run:
```
docker run -p 8000:8000 bitcoin-network-poc
```



