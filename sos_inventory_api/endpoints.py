from __future__ import annotations

from typing import Any, Generator, Optional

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
