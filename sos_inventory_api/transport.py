from __future__ import annotations

import threading
import time
from typing import Any, Optional

import httpx

from .auth import AuthProvider
from .exceptions import APIError, AuthenticationError, ThrottleLimitExceeded

API_BASE_URL = "https://api.sosinventory.com/api/v2"
MIN_REQUEST_INTERVAL = 0.5  # 500ms between requests
THROTTLE_MAX_RETRIES = 3
THROTTLE_BACKOFF_BASE = 1.0  # 1s, 2s, 4s
DEFAULT_TIMEOUT = 120.0  # seconds; some SOS API operations (e.g. DELETE) can be slow


class RateLimitedTransport:
    """HTTP transport with rate limiting, throttle retry, and auto token refresh."""

    def __init__(self, auth: AuthProvider, timeout: float = DEFAULT_TIMEOUT) -> None:
        self._auth = auth
        self._client = httpx.Client(base_url=API_BASE_URL, timeout=timeout)
        self._lock = threading.Lock()
        self._last_request_time = 0.0

    def request(
        self,
        method: str,
        path: str,
        params: Optional[dict[str, Any]] = None,
        json: Optional[Any] = None,
    ) -> dict[str, Any]:
        """Make a rate-limited, authenticated API request.

        Returns the parsed JSON response body as a dict.
        """
        for attempt in range(THROTTLE_MAX_RETRIES + 1):
            self._enforce_rate_limit()

            headers = {"Authorization": f"Bearer {self._auth.get_access_token()}"}
            resp = self._client.request(method, path, params=params, json=json, headers=headers)

            # Handle 401 by refreshing token and retrying once
            if resp.status_code == 401:
                self._auth.refresh()
                headers = {"Authorization": f"Bearer {self._auth.get_access_token()}"}
                self._enforce_rate_limit()
                resp = self._client.request(
                    method, path, params=params, json=json, headers=headers
                )
                if resp.status_code == 401:
                    raise AuthenticationError("Authentication failed after token refresh")

            if resp.status_code != 200:
                raise APIError(
                    message=resp.text,
                    status="http_error",
                    status_code=resp.status_code,
                )

            body: dict[str, Any] = resp.json()

            # SOS returns HTTP 200 with "Throttle limit exceeded" in message
            message = body.get("message", "")
            if isinstance(message, str) and "throttle limit exceeded" in message.lower():
                if attempt < THROTTLE_MAX_RETRIES:
                    backoff = THROTTLE_BACKOFF_BASE * (2**attempt)
                    time.sleep(backoff)
                    continue
                raise ThrottleLimitExceeded(
                    "Throttle limit exceeded after retries"
                )

            # Check for API-level errors
            status = body.get("status", "")
            if isinstance(status, str) and status.lower() != "ok" and status != "":
                raise APIError(
                    message=body.get("message", "Unknown error"),
                    status=status,
                    status_code=200,
                )

            return body

        # Should not reach here, but satisfy type checker
        raise ThrottleLimitExceeded("Throttle limit exceeded after retries")  # pragma: no cover

    def request_raw(
        self,
        method: str,
        path: str,
        params: Optional[dict[str, Any]] = None,
    ) -> httpx.Response:
        """Make a rate-limited, authenticated request and return the raw response.

        For endpoints that return a file instead of JSON (e.g. ``document/{id}/download``).
        Same rate limiting and 401 refresh-and-retry as :meth:`request`.
        """
        self._enforce_rate_limit()
        headers = {"Authorization": f"Bearer {self._auth.get_access_token()}"}
        resp = self._client.request(method, path, params=params, headers=headers)
        if resp.status_code == 401:
            self._auth.refresh()
            headers = {"Authorization": f"Bearer {self._auth.get_access_token()}"}
            self._enforce_rate_limit()
            resp = self._client.request(method, path, params=params, headers=headers)
            if resp.status_code == 401:
                raise AuthenticationError("Authentication failed after token refresh")
        if resp.status_code != 200:
            raise APIError(message=resp.text, status="http_error", status_code=resp.status_code)
        return resp

    def close(self) -> None:
        """Close the underlying HTTP client."""
        self._client.close()

    def _enforce_rate_limit(self) -> None:
        """Ensure at least MIN_REQUEST_INTERVAL seconds between requests."""
        with self._lock:
            now = time.monotonic()
            elapsed = now - self._last_request_time
            if elapsed < MIN_REQUEST_INTERVAL:
                time.sleep(MIN_REQUEST_INTERVAL - elapsed)
            self._last_request_time = time.monotonic()
