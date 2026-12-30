# SanMar SDK

A typed Python SDK for [SanMar](https://www.sanmar.com): its own web services, its
PromoStandards web services, and the data and order files on its SFTP server.

[Documentation](https://impressdesigns.github.io/sanmar-sdk/) · [Integration guides and versions](https://impressdesigns.github.io/sanmar-sdk/sources/)

## Install

```sh
uv add idi-sanmar-sdk
```

Python 3.14 or newer. SanMar's web services listen on port 8080, and its SFTP server on
port 2200; some networks block both.

## Quick start

```python
from sanmar_sdk import SanMar

sanmar = SanMar(123456, "sanmar-username", "sanmar-password")

# Look a style up, and check stock for one of its parts.
product = sanmar.promostandards.product_data.get("K500")
[stock] = sanmar.promostandards.inventory.get("K500", part_ids=["208284"])
```

## Contributing

[CONTRIBUTING.md](CONTRIBUTING.md) covers setup, pull requests and releases; [AGENTS.md](AGENTS.md) holds the checks, invariants and layout.
