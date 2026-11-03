# sos-inventory-api

A Python client library for the [SOS Inventory](https://www.sosinventory.com/) v2 REST API.

SOS Inventory is a cloud-based inventory management, manufacturing, and order management platform that integrates with QuickBooks Online. This library provides a clean, typed Python interface to its API, handling OAuth2 authentication, rate limiting, pagination, and token refresh automatically.

## Features

- **Full CRUD** for all 24 transaction endpoints (items, builds, purchase orders, sales orders, invoices, etc.)
- **Read-only access** to 20 reference endpoints (locations, UOM, accounts, etc.)
- **Bill of Materials** support via `client.item.get_bom(item_id)`
- **OAuth2** authentication with automatic token refresh
- **Rate limiting** — enforces the 500ms minimum interval required by the API
- **Auto-pagination** — `list_all()` generator transparently pages through all results
- **Typed** — built with Pydantic v2 and full mypy strict compliance

## Installation

```bash
pip install .
```

Requires Python 3.9+.

## Quick Start

```python
from sos_inventory_api import SOSInventoryClient, get_authorization_url, exchange_code_for_tokens

# Step 1: Direct the user to the OAuth authorization URL
url = get_authorization_url(client_id="your_client_id", redirect_uri="https://yourapp.com/callback")

# Step 2: After the user authorizes, exchange the code for tokens
tokens = exchange_code_for_tokens(
    client_id="your_client_id",
    client_secret="your_client_secret",
    code="code_from_callback",
    redirect_uri="https://yourapp.com/callback",
)

# Step 3: Use the client
with SOSInventoryClient(
    client_id="your_client_id",
    client_secret="your_client_secret",
    access_token=tokens["access_token"],
    refresh_token=tokens["refresh_token"],
    expires_in=tokens["expires_in"],
) as client:

    # List items
    resp = client.item.list(query="widget")
    for item in resp.data:
        print(item["name"])

    # Get a bill of materials
    bom = client.item.get_bom(item_id=123)

    # Create a build transaction
    client.build.create({
        "number": "auto",
        "date": "2026-04-06T12:00:00",
        "outputs": [{"lineNumber": 1, "item": {"id": 123}, "quantity": 5}],
        "inputs": [{"lineNumber": 1, "item": {"id": 456}, "quantity": 10}],
    })
```

## Token Refresh Persistence

Pass an `on_token_refresh` callback to persist updated tokens when they are automatically refreshed:

```python
def save_tokens(access_token, refresh_token, expires_in):
    # persist to your storage
    ...

client = SOSInventoryClient(..., on_token_refresh=save_tokens)
```

## Documents (file attachments)

Files attached to SOS records (transactions, customers, vendors) can be listed and downloaded:

```python
for doc in client.document.list_all():          # every document, with the records it's attached to
    print(doc["id"], doc["fileName"], doc["lines"])

docs = client.document.for_transaction("item receipt", 137)
f = client.document.download(docs[0]["id"])     # DownloadedDocument(file_name, content, content_type)
open(f.file_name, "wb").write(f.content)
```

These endpoints (`document`, `document/{id}`, `document/{id}/download`) are **not in SOS's published API reference**; they were found on 2026-11-03 and work with the normal OAuth token, but may change without notice. Notes:

- Each document's `lines` lists what it's attached to: `type` (`"item receipt"`, `"purchase order"`, `"sales order"`, `"invoice"`, `"vendor"`, `"customer"`, ...), `id`, `refNumber`.
- `GET document` ignores query filters (`transactionId`, `updatedsince`, ...) and always returns everything; `for_transaction()` filters client-side.
- A transaction's own `documents` field (e.g. on `itemreceipt/{id}`) comes back `null` for API clients, so use the `document` endpoint instead.

## API Documentation

The full SOS Inventory v2 API reference is included in [`sos-inventory-api.md`](sos-inventory-api.md). This covers all endpoints, object schemas, query parameters, and example payloads. Endpoints found beyond it are noted in this README (see Documents).

## Project Structure

```
sos_inventory_api/
├── client.py       # SOSInventoryClient — main entry point
├── auth.py         # OAuth2 flow and token management
├── transport.py    # HTTP client with rate limiting and retry logic
├── endpoints.py    # ReadOnlyEndpoint, CrudEndpoint, ItemEndpoint
├── models.py       # Pydantic models for API responses
└── exceptions.py   # Exception hierarchy
```

## Development

```bash
pip install -e ".[dev]"
mypy sos_inventory_api
ruff check sos_inventory_api
pytest
```

---

*This library was generated with [Claude](https://claude.ai) (Anthropic).*
