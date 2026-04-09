from __future__ import annotations


class SOSInventoryError(Exception):
    """Base exception for the SOS Inventory API client."""


class AuthenticationError(SOSInventoryError):
    """Raised when authentication fails (invalid or expired tokens)."""


class ThrottleLimitExceeded(SOSInventoryError):
    """Raised when the API throttle limit is exceeded after retries."""


class APIError(SOSInventoryError):
    """Raised when the API returns a non-ok status in the response body."""

    def __init__(self, message: str, status: str, status_code: int) -> None:
        self.message = message
        self.status = status
        self.status_code = status_code
        super().__init__(f"[{status_code}] {status}: {message}")


class OptimisticLockError(APIError):
    """Raised when a record has been modified since it was last read (syncToken mismatch)."""
