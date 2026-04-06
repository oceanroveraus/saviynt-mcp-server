"""
Saviynt EIC — 1.0 Authentication
Auto-generated from Postman collection v24.2 (2 tools)
"""
from __future__ import annotations
from typing import Optional, Any
import httpx
from fastmcp import FastMCP
from saviynt_mcp.auth import get_token, _url, _headers

mcp = FastMCP("saviynt-authentication")


@mcp.tool()
async def get_authorization_token(username: str = "", password: str = "") -> dict:
    """Authenticate with username and password to get a Bearer token."""
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/ECM/api/login"),
            json={"username": username, "password": password},
            headers={"Content-Type": "application/json", "Accept": "application/json"},
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def refresh_authorization_token() -> dict:
    """Refresh the Bearer token using SAVIYNT_REFRESH_TOKEN env var."""
    token = await get_token()
    return {"access_token": token, "note": "Token refreshed via SAVIYNT_REFRESH_TOKEN"}
