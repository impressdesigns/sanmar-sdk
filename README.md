# SanMar SDK

A typed Python SDK for [SanMar](https://www.sanmar.com): its own web services, its
PromoStandards web services, and the data and order files on its SFTP server.

- **Strict in, typed out.** Orders and lookups are validated Pydantic models, so a bad
  address or a comma in a PO number fails before anything is sent. Responses come back as
  typed records, with prices as `Decimal`.
- **No SOAP or file layouts to learn.** Each call is shaped into SanMar's payload in one
  place, including the PromoStandards fields SanMar requires and then ignores.
- **Streams.** SFTP files are parsed row by row as they download, zip archives included.

Documentation: https://impressdesigns.github.io/sanmar-sdk/. Its
[Sources](https://impressdesigns.github.io/sanmar-sdk/sources/) page names the revisions of
SanMar's integration guides the SDK is written against.

## Install

```sh
uv add idi-sanmar-sdk
```

Python 3.14 or newer. SanMar's web services listen on port 8080, and its SFTP server on
port 2200; some networks block both.

## Quick start

```python
from sanmar_sdk import SanMar, ShipMethod, ShipTo
from sanmar_sdk.promostandards import PromoStandardsOrder, PromoStandardsOrderLine

sanmar = SanMar(123456, "sanmar-username", "sanmar-password")

# Look a style up, and check stock for one of its parts.
product = sanmar.promostandards.product_data.get("K500")
[stock] = sanmar.promostandards.inventory.get("K500", part_ids=["208284"])

# Place an order.
order = PromoStandardsOrder(
    po_number="85496",
    ship_to=ShipTo(address1="1404 W MAIN ST", city="CARROLLTON", state="TX", zip_code="75006"),
    ship_method=ShipMethod.UPS_GROUND,
    lines=[PromoStandardsOrderLine(part_id="208284", quantity=12)],
)
transaction_id = sanmar.promostandards.purchase_orders.send(order)
```

## Contributing

[CONTRIBUTING.md](CONTRIBUTING.md) covers setup, pull requests and releases; [AGENTS.md](AGENTS.md) holds the checks, invariants and layout.
