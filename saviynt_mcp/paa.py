"""
Saviynt EIC — 13.0 PAA
Auto-generated from Postman collection v24.2 (1 tools)
"""
from __future__ import annotations
from typing import Optional, Any
import httpx
from fastmcp import FastMCP
from saviynt_mcp.auth import get_token, _url, _headers

mcp = FastMCP("saviynt-paa")

@mcp.tool()
async def get_access_recommendations(userkey: Optional[Any] = "2444562", endpointkey: Optional[Any] = "201", entitlementtypekey: Optional[Any] = "101", entitlement_valuekey: Optional[Any] = "102", max: Optional[Any] = "100", offset: Optional[Any] = "0", extra: Optional[dict] = None) -> dict:
    """
    This API provides the count and details of all the recommended entitlements associated with that entitlement type and displays relevance scores to requestors while requesting access.

The `Authorizati

    Folder: 13.0 PAA
    Method: POST /ECM/{path}/getAccessRecommendations
    Body fields: userkey, endpointkey, entitlementtypekey, entitlement_valuekey, max, offset
    """
    access_token = await get_token()
    payload: dict = {}
    if userkey is not None: payload["userkey"] = userkey
    if endpointkey is not None: payload["endpointkey"] = endpointkey
    if entitlementtypekey is not None: payload["entitlementtypekey"] = entitlementtypekey
    if entitlement_valuekey is not None: payload["entitlement_valuekey"] = entitlement_valuekey
    if max is not None: payload["max"] = max
    if offset is not None: payload["offset"] = offset
    if extra: payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(_url("/ECM/{path}/getAccessRecommendations"), json=payload, headers=_headers(access_token))
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}
