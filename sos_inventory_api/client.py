from __future__ import annotations

from typing import Callable, Optional

from .auth import AuthProvider
from .endpoints import CrudEndpoint, DocumentEndpoint, ItemEndpoint, ReadOnlyEndpoint
from .transport import RateLimitedTransport

# Maps Python attribute name -> API endpoint path.
# Python reserved words get a trailing underscore.
_TRANSACTION_ENDPOINTS: dict[str, str] = {
    "adjustment": "adjustment",
    "build": "build",
    "customer": "customer",
    "estimate": "estimate",
    "invoice": "invoice",
    "itemreceipt": "itemreceipt",
    "job": "job",
    "lot": "lot",
    "pickticket": "pickticket",
    "process": "process",
    "purchaseorder": "purchaseorder",
    "rental": "rental",
    "rentalreturn": "rentalreturn",
    "return_": "return",
    "returntovendor": "returntovendor",
    "rma": "rma",
    "salesorder": "salesorder",
    "salesreceipt": "salesreceipt",
    "serialnumber": "serialnumber",
    "shipment": "shipment",
    "transfer": "transfer",
    "vendor": "vendor",
    "workorder": "workorder",
}

_REFERENCE_ENDPOINTS: dict[str, str] = {
    "account": "account",
    "bins": "bins",
    "channel": "channel",
    "class_": "class",
    "customfield": "customfield",
    "department": "department",
    "location": "location",
    "orderstage": "orderstage",
    "paymentmethod": "paymentmethod",
    "pricetier": "pricetier",
    "priority": "priority",
    "salesrep": "salesrep",
    "shipmethod": "shipmethod",
    "taxcode": "taxcode",
    "terms": "terms",
    "uom": "uom",
    "user": "user",
    "warranty": "warranty",
    "workcenter": "workcenter",
    "worker": "worker",
}


class SOSInventoryClient:
    """Main client for the SOS Inventory API.

    Usage::

        with SOSInventoryClient(
            client_id="...",
            client_secret="...",
            access_token="...",
            refresh_token="...",
            expires_in=7775999,
        ) as client:
            items = client.item.list()
            customers = client.customer.list_all()
    """

    # Type annotations for IDE autocompletion.
    # Transaction endpoints (CrudEndpoint)
    adjustment: CrudEndpoint
    build: CrudEndpoint
    customer: CrudEndpoint
    estimate: CrudEndpoint
    invoice: CrudEndpoint
    item: ItemEndpoint
    itemreceipt: CrudEndpoint
    job: CrudEndpoint
    lot: CrudEndpoint
    pickticket: CrudEndpoint
    process: CrudEndpoint
    purchaseorder: CrudEndpoint
    rental: CrudEndpoint
    rentalreturn: CrudEndpoint
    return_: CrudEndpoint
    returntovendor: CrudEndpoint
    rma: CrudEndpoint
    salesorder: CrudEndpoint
    salesreceipt: CrudEndpoint
    serialnumber: CrudEndpoint
    shipment: CrudEndpoint
    transfer: CrudEndpoint
    vendor: CrudEndpoint
    workorder: CrudEndpoint

    # Reference endpoints (ReadOnlyEndpoint)
    account: ReadOnlyEndpoint
    bins: ReadOnlyEndpoint
    channel: ReadOnlyEndpoint
    class_: ReadOnlyEndpoint
    customfield: ReadOnlyEndpoint
    department: ReadOnlyEndpoint
    location: ReadOnlyEndpoint
    orderstage: ReadOnlyEndpoint
    paymentmethod: ReadOnlyEndpoint
    pricetier: ReadOnlyEndpoint
    priority: ReadOnlyEndpoint
    salesrep: ReadOnlyEndpoint
    shipmethod: ReadOnlyEndpoint
    taxcode: ReadOnlyEndpoint
    terms: ReadOnlyEndpoint
    uom: ReadOnlyEndpoint
    user: ReadOnlyEndpoint
    warranty: ReadOnlyEndpoint
    workcenter: ReadOnlyEndpoint
    worker: ReadOnlyEndpoint

    # Documents (file attachments; not in SOS's published API reference)
    document: DocumentEndpoint

    def __init__(
        self,
        client_id: str,
        client_secret: str,
        access_token: str,
        refresh_token: str,
        expires_in: int = 7775999,
        on_token_refresh: Optional[Callable[[str, str, int], None]] = None,
        timeout: float = 120.0,
    ) -> None:
        self._auth = AuthProvider(
            client_id=client_id,
            client_secret=client_secret,
            access_token=access_token,
            refresh_token=refresh_token,
            expires_in=expires_in,
            on_token_refresh=on_token_refresh,
        )
        self._transport = RateLimitedTransport(self._auth, timeout=timeout)

        # Create transaction endpoints
        for attr_name, api_path in _TRANSACTION_ENDPOINTS.items():
            setattr(self, attr_name, CrudEndpoint(self._transport, api_path))

        # Item endpoint gets special treatment (has BOM support)
        self.item = ItemEndpoint(self._transport, "item")

        # Documents: list, get, download (see DocumentEndpoint)
        self.document = DocumentEndpoint(self._transport, "document")

        # Create reference endpoints
        for attr_name, api_path in _REFERENCE_ENDPOINTS.items():
            setattr(self, attr_name, ReadOnlyEndpoint(self._transport, api_path))

    def close(self) -> None:
        """Close the underlying HTTP transport."""
        self._transport.close()

    def __enter__(self) -> SOSInventoryClient:
        return self

    def __exit__(self, *args: object) -> None:
        self.close()
