from __future__ import annotations

import re
from typing import Any, Generator, NamedTuple, Optional

from .models import ListResponse
from .transport import RateLimitedTransport

DEFAULT_PAGE_SIZE = 200


class ReadOnlyEndpoint:
    """Provides list and get operations for read-only reference endpoints."""

    def __init__(self, transport: RateLimitedTransport, endpoint_name: str) -> None:
        self._transport = transport
        self._endpoint_name = endpoint_name

    def list(
        self,
        start: Optional[int] = None,
        max_results: Optional[int] = None,
        **params: Any,
    ) -> ListResponse:
        """Query records with optional pagination parameters."""
        query: dict[str, Any] = {}
        if start is not None:
            query["start"] = start
        if max_results is not None:
            query["maxresults"] = max_results
        query.update(params)
        data = self._transport.request("GET", self._endpoint_name, params=query)
        return ListResponse.model_validate(data)

    def list_all(self, **params: Any) -> Generator[dict[str, Any], None, None]:
        """Auto-paginating generator that yields all records across pages."""
        start = 1
        while True:
            resp = self.list(start=start, max_results=DEFAULT_PAGE_SIZE, **params)
            yield from resp.data
            if len(resp.data) < DEFAULT_PAGE_SIZE:
                break
            start += len(resp.data)

    def get(self, record_id: int) -> dict[str, Any]:
        """Retrieve a single record by ID."""
        data = self._transport.request("GET", f"{self._endpoint_name}/{record_id}")
        # Single-record responses return {"data": {dict}, ...} without count/totalCount,
        # while list responses return {"data": [list], "count": N, "totalCount": N, ...}.
        raw = data.get("data")
        if isinstance(raw, dict):
            return raw
        resp = ListResponse.model_validate(data)
        return resp.data[0]


class CrudEndpoint(ReadOnlyEndpoint):
    """Provides full CRUD operations for transaction endpoints."""

    def create(self, payload: dict[str, Any]) -> dict[str, Any]:
        """Create a new record. Returns the API response body."""
        result: dict[str, Any] = self._transport.request(
            "POST", self._endpoint_name, json=payload
        )
        return result

    def update(self, record_id: int, payload: dict[str, Any]) -> dict[str, Any]:
        """Update an existing record. Returns the API response body."""
        result: dict[str, Any] = self._transport.request(
            "PUT", f"{self._endpoint_name}/{record_id}", json=payload
        )
        return result

    def delete(self, record_id: int) -> dict[str, Any]:
        """Delete a record by ID. Returns the API response body."""
        result: dict[str, Any] = self._transport.request(
            "DELETE", f"{self._endpoint_name}/{record_id}"
        )
        return result


class ItemEndpoint(CrudEndpoint):
    """Item endpoint with additional BOM (Bill of Materials) support."""

    def get_bom(self, item_id: int) -> dict[str, Any]:
        """Retrieve the bill of materials for an item."""
        result: dict[str, Any] = self._transport.request(
            "GET", f"{self._endpoint_name}/{item_id}/bom"
        )
        return result


class DownloadedDocument(NamedTuple):
    file_name: str
    content: bytes
    content_type: str


class DocumentEndpoint(ReadOnlyEndpoint):
    """Documents (file attachments) on SOS transactions, customers and vendors.

    Not in SOS's published v2 API reference (checked 2026-11-03), but served by
    ``api.sosinventory.com/api/v2`` with the normal OAuth token:

    - ``GET document`` lists every document. Each record has ``id``, ``fileName``,
      ``description``, ``uploadedDate`` and ``lines``: the records it is attached to,
      each ``{"type": "item receipt" | "purchase order" | "sales order" | "invoice" |
      "vendor" | "customer" | ..., "id", "refNumber", "displayName", "date", "memo"}``.
      Query filters such as ``transactionId`` or ``updatedsince`` are ignored: it
      always returns everything (use :meth:`for_transaction` to filter).
    - ``GET document/{id}`` returns one document.
    - ``GET document/{id}/download`` returns the file itself.

    Transaction records (e.g. ``itemreceipt/{id}``) have a ``documents`` field, but it
    comes back ``null`` for OAuth API clients; only SOS's own web app gets it filled.
    """

    def for_transaction(self, transaction_type: str, transaction_id: int) -> list[dict[str, Any]]:
        """Documents attached to one record, e.g. ``("item receipt", 137)``.

        ``transaction_type`` is the lower-case name SOS uses in ``lines[].type``.
        Reads the whole document list (the server ignores filters).
        """
        return [
            doc for doc in self.list_all()
            if any(line.get("type") == transaction_type and line.get("id") == transaction_id
                   for line in doc.get("lines") or [])
        ]

    def download(self, document_id: int) -> DownloadedDocument:
        """Download a document's file (``GET document/{id}/download``)."""
        resp = self._transport.request_raw("GET", f"{self._endpoint_name}/{document_id}/download")
        disposition = resp.headers.get("content-disposition", "")
        match = re.search(r'filename="?([^";]+)"?', disposition)
        file_name = match.group(1) if match else f"document-{document_id}"
        content_type = resp.headers.get("content-type", "application/octet-stream").split(";")[0]
        return DownloadedDocument(file_name, resp.content, content_type)
