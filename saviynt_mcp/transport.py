"""
Saviynt EIC — 14.0 Transport
Auto-generated from Postman collection v24.2 (3 tools)
"""
from __future__ import annotations
from typing import Optional, Any
import httpx
from fastmcp import FastMCP
from saviynt_mcp.auth import get_token, _url, _headers

mcp = FastMCP("saviynt-transport")

@mcp.tool()
async def export_package(updateuser: Optional[Any] = "admin", transportowner: Optional[Any] = "true", transportmembers: Optional[Any] = "true", exportonline: Optional[Any] = "false", exportpath: Optional[Any] = "/saviynt_shared/testexport/transportPackage", objectstoexport: Optional[Any] = {'savRoles': ['ROLE_ADMIN'], 'emailTemplate': ['Account Password Expiry Email', 'Entitlement Expiry Email']}, businessjustification: Optional[Any] = "justified...", extra: Optional[dict] = None) -> dict:
    """
    This API creates a compressed file containing objects specified for T2P migration.

The `Authorization` must have `Bearer` followed by `Token`. 

Mandatory params: 

`exportonline`(can be true or fals

    Folder: 14.0 Transport
    Method: POST /ECM/api/v5/exportTransportPackage
    Body fields: updateuser, transportowner, transportmembers, exportonline, exportpath, objectstoexport, businessjustification
    """
    access_token = await get_token()
    payload: dict = {}
    if updateuser is not None: payload["updateuser"] = updateuser
    if transportowner is not None: payload["transportowner"] = transportowner
    if transportmembers is not None: payload["transportmembers"] = transportmembers
    if exportonline is not None: payload["exportonline"] = exportonline
    if exportpath is not None: payload["exportpath"] = exportpath
    if objectstoexport is not None: payload["objectstoexport"] = objectstoexport
    if businessjustification is not None: payload["businessjustification"] = businessjustification
    if extra: payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(_url("/ECM/api/v5/exportTransportPackage"), json=payload, headers=_headers(access_token))
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}

@mcp.tool()
async def import_package(updateuser: Optional[Any] = "admin", packagetoimport: Optional[Any] = "/saviynt_shared/testexport/transportPackage/transport_admin_2023-01-13_10-19-11(UTC).zip", businessjustification: Optional[Any] = "test", extra: Optional[dict] = None) -> dict:
    """
    This API imports a compressed file containing objects specified for T2P migration.

The `Authorization` must have `Bearer` followed by `Token`. 

Mandatory params: 

`packagetoimport` - Complete path 

    Folder: 14.0 Transport
    Method: POST /ECM/api/v5/importTransportPackage
    Body fields: updateuser, packagetoimport, businessjustification
    """
    access_token = await get_token()
    payload: dict = {}
    if updateuser is not None: payload["updateuser"] = updateuser
    if packagetoimport is not None: payload["packagetoimport"] = packagetoimport
    if businessjustification is not None: payload["businessjustification"] = businessjustification
    if extra: payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(_url("/ECM/api/v5/importTransportPackage"), json=payload, headers=_headers(access_token))
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}

@mcp.tool()
async def transport_status(operation: Optional[Any] = "export", filename: Optional[Any] = "transport_admin_2023-01-13_13-27-43(UTC).zip", extra: Optional[dict] = None) -> dict:
    """
    This API obtains the status of the transport request (import, export, or transfer), and helps in confirming whether the transport was completed successfully or failed.

**Note**: This API returns the 

    Folder: 14.0 Transport
    Method: GET /ECM/api/v5/transportPackageStatus
    Body fields: operation, filename
    """
    access_token = await get_token()
    payload: dict = {}
    if operation is not None: payload["operation"] = operation
    if filename is not None: payload["filename"] = filename
    if extra: payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.get(_url("/ECM/api/v5/transportPackageStatus"), headers=_headers(access_token))
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}
