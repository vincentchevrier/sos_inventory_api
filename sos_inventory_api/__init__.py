"""SOS Inventory API client library."""

from .auth import exchange_code_for_tokens, get_authorization_url
from .client import SOSInventoryClient
from .endpoints import DownloadedDocument
from .exceptions import (
    APIError,
    AuthenticationError,
    OptimisticLockError,
    SOSInventoryError,
    ThrottleLimitExceeded,
)
from .models import ListResponse, Reference
from .recursive_build import collect_builds_for_item, execute_builds

__all__ = [
    "SOSInventoryClient",
    "DownloadedDocument",
    "get_authorization_url",
    "exchange_code_for_tokens",
    "SOSInventoryError",
    "AuthenticationError",
    "ThrottleLimitExceeded",
    "APIError",
    "OptimisticLockError",
    "Reference",
    "ListResponse",
    "collect_builds_for_item",
    "execute_builds",
]
