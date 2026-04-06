"""
Saviynt EIC — authentication helpers.

All tools obtain their Bearer token by calling `get_token()`.
The token is fetched via the OAuth refresh-token flow using
SAVIYNT_REFRESH_TOKEN, then cached in memory until it nears expiry.

URL convention
--------------
Most endpoints follow:  {BASE_URL}/ECM/{path}/{endpoint}
where `path` defaults to "api" (SAVIYNT_API_PATH env var).

Special variants resolved by _url():
  /ECM/{path}/foo      ->  {BASE_URL}/ECM/{api_path}/foo
  /ECMv6/{path}/foo    ->  {BASE_URL}/ECMv6/{api_path}/foo
  /ECM{path}/foo       ->  {BASE_URL}/ECM{api_path}/foo   (no slash)
  /{path}/foo          ->  {BASE_URL}/{api_path}/foo
  /ECM/api/foo         ->  {BASE_URL}/ECM/api/foo         (literal, no substitution)
  /ECM/oauth/foo       ->  {BASE_URL}/ECM/oauth/foo       (literal)
"""

from __future__ import annotations

import os
import time
import httpx

from saviynt_mcp.logger import logger

BASE_URL: str = os.environ.get(
    "SAVIYNT_BASE_URL", "https://your-tenant.saviyntcloud.com"
).rstrip("/")
API_PATH: str = os.environ.get("SAVIYNT_API_PATH", "api")
REFRESH_TOKEN: str | None = os.environ.get("SAVIYNT_REFRESH_TOKEN")

# ── in-memory token cache ──────────────────────────────────────────────────
_cached_token: str | None = None
_token_expiry: float = 0.0  # monotonic timestamp


def _url(path_template: str) -> str:
    """
    Resolve a path template (with optional {path} placeholder) to a full URL.

    Examples
    --------
    _url("/ECM/{path}/createUser")   -> "https://tenant.com/ECM/api/createUser"
    _url("/ECMv6/{path}/savroles")   -> "https://tenant.com/ECMv6/api/savroles"
    _url("/ECM/api/login")           -> "https://tenant.com/ECM/api/login"
    _url("/{path}/createEndpoint")   -> "https://tenant.com/api/createEndpoint"
    """
    resolved = path_template.replace("{path}", API_PATH)
    logger.info(f"Resolved URL: {resolved}")
    return f"{BASE_URL}{resolved}"


def _headers(token: str | None = None) -> dict:
    h = {"Content-Type": "application/json", "Accept": "application/json"}
    if token:
        h["Authorization"] = f"Bearer {token}"
    return h


async def get_token() -> str:
    """
    Return a valid Bearer token, refreshing via SAVIYNT_REFRESH_TOKEN if needed.

    Raises RuntimeError if SAVIYNT_REFRESH_TOKEN is not set or the refresh fails.
    """
    global _cached_token, _token_expiry

    if _cached_token and time.monotonic() < _token_expiry:
        return _cached_token

    refresh = REFRESH_TOKEN
    if not refresh:
        raise RuntimeError(
            "SAVIYNT_REFRESH_TOKEN environment variable is not set. "
            "Set it before starting the MCP server."
        )

    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            f"{BASE_URL}/ECM/oauth/access_token",
            data={"grant_type": "refresh_token", "refresh_token": refresh},
            headers={"Content-Type": "application/x-www-form-urlencoded"},
        )

    if resp.status_code != 200:
        raise RuntimeError(
            f"Token refresh failed: HTTP {resp.status_code} — {resp.text[:300]}"
        )

    try:
        payload = resp.json()
    except Exception as exc:
        raise RuntimeError(
            f"Token refresh returned non-JSON: {resp.text[:300]}"
        ) from exc

    token = payload.get("access_token") or payload.get("token")
    if not token:
        raise RuntimeError(f"No access_token in refresh response: {payload}")

    expires_in: int = int(payload.get("expires_in", 3600))
    _cached_token = token
    _token_expiry = time.monotonic() + expires_in - 60

    return _cached_token
