"""
Saviynt EIC — 6.0 Attestations
Auto-generated from Postman collection v24.2 (6 tools)
"""
from __future__ import annotations
from typing import Optional, Any
import httpx
from fastmcp import FastMCP
from saviynt_mcp.auth import get_token, _url, _headers

mcp = FastMCP("saviynt-attestations")

@mcp.tool()
async def fetch_attestation_list(extra: Optional[dict] = None) -> dict:
    """
    This API call can be used to fetch Attestation list from SSM for a given user.

The `Authorization` must have `Bearer` followed by `Token`. 

Mandatory params: 
`userName`

Optional params:
`m

    Folder: 6.0 Attestations
    Method: POST /ECM/{path}/fetchAttestationsList
    """
    access_token = await get_token()
    payload: dict = {}
    if extra: payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(_url("/ECM/{path}/fetchAttestationsList"), json=payload, headers=_headers(access_token))
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}

@mcp.tool()
async def fetch_attestation_details(extra: Optional[dict] = None) -> dict:
    """
    This API call can be used to fetch Attestation details for a particular attestation from SSM.

The `Authorization` must have `Bearer` followed by `Token`. 

Mandatory params:  

`userName` - thi

    Folder: 6.0 Attestations
    Method: POST /ECM/{path}/fetchAttestationDetails
    """
    access_token = await get_token()
    payload: dict = {}
    if extra: payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(_url("/ECM/{path}/fetchAttestationDetails"), json=payload, headers=_headers(access_token))
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}

@mcp.tool()
async def certify_usermanager_requests(verifications: Optional[Any] = [{'id': '13', 'employee': 'dbailey', 'verifier': 'admin', 'action': 'DOESNOTWORKFORME'}], extra: Optional[dict] = None) -> dict:
    """
    This API can be used to certify users employment status for user manager attestation.

The `Authorization` must have `Bearer` followed by `Token`. 

Mandatory params: 

`verifications` - 

`em

    Folder: 6.0 Attestations
    Method: POST /ECM/{path}/certifyUserManagerRequests
    Body fields: verifications
    """
    access_token = await get_token()
    payload: dict = {}
    if verifications is not None: payload["verifications"] = verifications
    if extra: payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(_url("/ECM/{path}/certifyUserManagerRequests"), json=payload, headers=_headers(access_token))
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}

@mcp.tool()
async def fetch_attestation_account_entitlement_details(extra: Optional[dict] = None) -> dict:
    """
    This API call can be used to get the details, status, and keys for accounts and entitlements within user manager attestation.

The `Authorization` must have `Bearer` followed by `Token`. 

Mandato

    Folder: 6.0 Attestations
    Method: POST /ECM/{path}/fetchAttAccEntDetails
    """
    access_token = await get_token()
    payload: dict = {}
    if extra: payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(_url("/ECM/{path}/fetchAttAccEntDetails"), json=payload, headers=_headers(access_token))
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}

@mcp.tool()
async def approve_reject_attestation_account_details(attid: Optional[Any] = "12", verifier: Optional[Any] = "admin", users: Optional[Any] = [{'userattkey': '141679', 'certified': 'WORKSFORME'}], accounts: Optional[Any] = [{'accattkey': '3', 'userattkey': '141679', 'certified': 'Yes'}], entitlements: Optional[Any] = [{'accattkey': '3', 'userattkey': '141679', 'certified': 'Yes', 'entattkey': '67'}], comments: Optional[Any] = "att comment", extra: Optional[dict] = None) -> dict:
    """
    This API can be used to approve or reject accounts or entitlements for a user manager attestation.

The `Authorization` must have `Bearer` followed by `Token`. 

Mandatory params: 

`attid` - at

    Folder: 6.0 Attestations
    Method: POST /ECM/{path}/approveRejectAttAccEntDetails
    Body fields: attid, verifier, users, accounts, entitlements, comments
    """
    access_token = await get_token()
    payload: dict = {}
    if attid is not None: payload["attid"] = attid
    if verifier is not None: payload["verifier"] = verifier
    if users is not None: payload["users"] = users
    if accounts is not None: payload["accounts"] = accounts
    if entitlements is not None: payload["entitlements"] = entitlements
    if comments is not None: payload["comments"] = comments
    if extra: payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(_url("/ECM/{path}/approveRejectAttAccEntDetails"), json=payload, headers=_headers(access_token))
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}

@mcp.tool()
async def lock_attestation(extra: Optional[dict] = None) -> dict:
    """
    This API can be used to lock a completed attestation, which is not locked. Once the attestation is locked using lockAttestation, no changes can be made to the attestation.

The `Authorization` must 

    Folder: 6.0 Attestations
    Method: POST /ECM/{path}/lockAttestation
    """
    access_token = await get_token()
    payload: dict = {}
    if extra: payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(_url("/ECM/{path}/lockAttestation"), json=payload, headers=_headers(access_token))
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}
