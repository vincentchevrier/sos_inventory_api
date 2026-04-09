from __future__ import annotations

import threading
import time
from typing import Any, Callable, Optional
from urllib.parse import urlencode

import httpx

from .exceptions import AuthenticationError
from .models import TokenResponse

BASE_URL = "https://api.sosinventory.com"
TOKEN_URL = f"{BASE_URL}/oauth2/token"
AUTHORIZE_URL = f"{BASE_URL}/oauth2/authorize"

# Refresh proactively when within this many seconds of expiry (24 hours).
REFRESH_THRESHOLD_SECONDS = 24 * 60 * 60


def get_authorization_url(client_id: str, redirect_uri: str) -> str:
    """Build the URL to direct a user to for OAuth2 authorization."""
    params = {
        "response_type": "code",
        "client_id": client_id,
        "redirect_uri": redirect_uri,
    }
    return f"{AUTHORIZE_URL}?{urlencode(params)}"


def exchange_code_for_tokens(
    client_id: str,
    client_secret: str,
    code: str,
    redirect_uri: str,
) -> dict[str, Any]:
    """Exchange an authorization code for access and refresh tokens.

    Returns the raw token response dict with keys:
    access_token, token_type, expires_in, refresh_token.
    """
    data = {
        "grant_type": "authorization_code",
        "client_id": client_id,
        "client_secret": client_secret,
        "code": code,
        "redirect_uri": redirect_uri,
    }
    with httpx.Client() as client:
        resp = client.post(TOKEN_URL, data=data)
        if resp.status_code != 200:
            raise AuthenticationError(f"Token exchange failed: {resp.status_code} {resp.text}")
        result: dict[str, Any] = resp.json()
        return result


class AuthProvider:
    """Manages OAuth2 access and refresh tokens with thread-safe auto-refresh."""

    def __init__(
        self,
        client_id: str,
        client_secret: str,
        access_token: str,
        refresh_token: str,
        expires_in: int,
        on_token_refresh: Optional[Callable[[str, str, int], None]] = None,
    ) -> None:
        self._client_id = client_id
        self._client_secret = client_secret
        self._access_token = access_token
        self._refresh_token = refresh_token
        self._expires_at = time.monotonic() + expires_in
        self._on_token_refresh = on_token_refresh
        self._lock = threading.Lock()

    def get_access_token(self) -> str:
        """Return the current access token, refreshing proactively if near expiry."""
        with self._lock:
            if time.monotonic() >= self._expires_at - REFRESH_THRESHOLD_SECONDS:
                self._do_refresh()
            return self._access_token

    def refresh(self) -> None:
        """Force a token refresh."""
        with self._lock:
            self._do_refresh()

    def _do_refresh(self) -> None:
        """Perform the actual token refresh (must be called while holding _lock)."""
        data = {
            "grant_type": "refresh_token",
            "refresh_token": self._refresh_token,
        }
        with httpx.Client() as client:
            resp = client.post(TOKEN_URL, data=data)
            if resp.status_code != 200:
                raise AuthenticationError(
                    f"Token refresh failed: {resp.status_code} {resp.text}"
                )
            token_resp = TokenResponse.model_validate(resp.json())

        self._access_token = token_resp.access_token
        self._refresh_token = token_resp.refresh_token
        self._expires_at = time.monotonic() + token_resp.expires_in

        if self._on_token_refresh is not None:
            self._on_token_refresh(
                token_resp.access_token,
                token_resp.refresh_token,
                token_resp.expires_in,
            )
