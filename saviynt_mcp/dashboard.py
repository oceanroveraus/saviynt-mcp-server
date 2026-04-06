"""
Saviynt EIC — 11.0 Dashboard
Auto-generated from Postman collection v24.2 (3 tools)
"""
from __future__ import annotations
from typing import Optional, Any
import httpx
from fastmcp import FastMCP
from saviynt_mcp.auth import get_token, _url, _headers

mcp = FastMCP("saviynt-dashboard")

@mcp.tool()
async def retrieve_dashboard_tiles_data(extra: Optional[dict] = None) -> dict:
    """
    This API call can be used to fetch details like number of open userrequests, number of attestations, number of delegates, and number of pending approvals for a specific user. 

The `Authorization` m

    Folder: 11.0 Dashboard
    Method: POST /ECM/{path}/mobileDashboard
    """
    access_token = await get_token()
    payload: dict = {}
    if extra: payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(_url("/ECM/{path}/mobileDashboard"), json=payload, headers=_headers(access_token))
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}

@mcp.tool()
async def retrieve_dashboard_account_data(extra: Optional[dict] = None) -> dict:
    """
    The `Authorization` must have `Bearer` followed by `Token`. 

No params

    Folder: 11.0 Dashboard
    Method: POST /ECM/{path}/retrieveDashboardAccountData
    """
    access_token = await get_token()
    payload: dict = {}
    if extra: payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(_url("/ECM/{path}/retrieveDashboardAccountData"), json=payload, headers=_headers(access_token))
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}

@mcp.tool()
async def retrieve_dashboard_data(extra: Optional[dict] = None) -> dict:
    """
    The `Authorization` must have `Bearer` followed by `Token`.

No params

    Folder: 11.0 Dashboard
    Method: POST /ECM/{path}/retrieveDashboardData
    """
    access_token = await get_token()
    payload: dict = {}
    if extra: payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(_url("/ECM/{path}/retrieveDashboardData"), json=payload, headers=_headers(access_token))
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}
