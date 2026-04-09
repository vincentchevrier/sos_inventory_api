from __future__ import annotations

from typing import Any, Optional

from pydantic import BaseModel


class Reference(BaseModel):
    """A reference to a related record (e.g., vendor, customer, location)."""

    id: int
    name: Optional[str] = None


class ListResponse(BaseModel):
    """Response envelope for list/query endpoints."""

    count: int
    totalCount: int
    data: list[dict[str, Any]]
    status: str
    message: str


class StatusResponse(BaseModel):
    """Response envelope for create/update/delete operations."""

    status: str
    message: str


class TokenResponse(BaseModel):
    """Response from the OAuth2 token endpoint."""

    access_token: str
    token_type: str
    expires_in: int
    refresh_token: str
