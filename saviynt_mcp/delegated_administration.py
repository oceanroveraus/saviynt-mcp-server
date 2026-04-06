"""
Saviynt EIC — 5.0 Delegated Administration
Auto-generated from Postman collection v24.2 (5 tools)
"""
from __future__ import annotations
from typing import Optional, Any
import httpx
from fastmcp import FastMCP
from saviynt_mcp.auth import get_token, _url, _headers

mcp = FastMCP("saviynt-delegated_administration")

@mcp.tool()
async def get_delegate_user_list(parentusername: Optional[Any] = "acook", searchcriteria: Optional[Any] = "d*", max: Optional[Any] = "2", extra: Optional[dict] = None) -> dict:
    """
    This API returns list of users that are allowed to be added as delegate for a parentuser in SSM.

The `Authorization` must have `Bearer` followed by `Token`.

Mandatory params:

`parentusername`

Opti

    Folder: 5.0 Delegated Administration
    Method: GET /ECM/{path}/getDelegateUserList
    Body fields: parentusername, searchCriteria, max
    """
    access_token = await get_token()
    payload: dict = {}
    if parentusername is not None: payload["parentusername"] = parentusername
    if searchcriteria is not None: payload["searchCriteria"] = searchcriteria
    if max is not None: payload["max"] = max
    if extra: payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.get(_url("/ECM/{path}/getDelegateUserList"), headers=_headers(access_token))
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}

@mcp.tool()
async def create_delegate(username: Optional[Any] = "admin", name: Optional[Any] = "delegatetest", delegateusername: Optional[Any] = "dbailey", delegatestartdate: Optional[Any] = "10142018", delegateenddate: Optional[Any] = "08182019", parentusername: Optional[Any] = "acook", description: Optional[Any] = None, extra: Optional[dict] = None) -> dict:
    """
    This method creates a new delegate for a parent User. The input parameters of this method contains the details of the Parent User as well as the one to whom the Delegation is carried out.

The `Author

    Folder: 5.0 Delegated Administration
    Method: POST /ECM/{path}/createDelegate
    Body fields: userName, name, delegateusername, delegatestartdate, delegateenddate, parentusername, description
    """
    access_token = await get_token()
    payload: dict = {}
    if username is not None: payload["userName"] = username
    if name is not None: payload["name"] = name
    if delegateusername is not None: payload["delegateusername"] = delegateusername
    if delegatestartdate is not None: payload["delegatestartdate"] = delegatestartdate
    if delegateenddate is not None: payload["delegateenddate"] = delegateenddate
    if parentusername is not None: payload["parentusername"] = parentusername
    if description is not None: payload["description"] = description
    if extra: payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(_url("/ECM/{path}/createDelegate"), json=payload, headers=_headers(access_token))
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}

@mcp.tool()
async def fetch_existing_delegates_list(username: Optional[Any] = "acook", status: Optional[Any] = "ACTIVE", max: Optional[Any] = "2", extra: Optional[dict] = None) -> dict:
    """
    This API is used to retrieve the list of existing delegates and their details.
If any optional parameter is not specified then only active delegates are displayed.

The `Authorization` must have `Bear

    Folder: 5.0 Delegated Administration
    Method: POST /ECM/{path}/fetchDelegatesList
    Body fields: userName, status, max
    """
    access_token = await get_token()
    payload: dict = {}
    if username is not None: payload["userName"] = username
    if status is not None: payload["status"] = status
    if max is not None: payload["max"] = max
    if extra: payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(_url("/ECM/{path}/fetchDelegatesList"), json=payload, headers=_headers(access_token))
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}

@mcp.tool()
async def edit_delegate(username: Optional[Any] = "admin", key: Optional[Any] = "27", name: Optional[Any] = "delegatetest", delegateusername: Optional[Any] = "acook", parentusername: Optional[Any] = "dbailey", delegatestartdate: Optional[Any] = "09142018", delegateenddate: Optional[Any] = "10122018", description: Optional[Any] = "test", extra: Optional[dict] = None) -> dict:
    """
    This method is used to edit a specific delegate. The input parameters of this method contain the details of the Parent User as well as the one to whom the Delegation is carried out.

The `Authorizatio

    Folder: 5.0 Delegated Administration
    Method: POST /ECM/{path}/editDelegate
    Body fields: userName, key, name, delegateusername, parentusername, delegatestartdate, delegateenddate, description
    """
    access_token = await get_token()
    payload: dict = {}
    if username is not None: payload["userName"] = username
    if key is not None: payload["key"] = key
    if name is not None: payload["name"] = name
    if delegateusername is not None: payload["delegateusername"] = delegateusername
    if parentusername is not None: payload["parentusername"] = parentusername
    if delegatestartdate is not None: payload["delegatestartdate"] = delegatestartdate
    if delegateenddate is not None: payload["delegateenddate"] = delegateenddate
    if description is not None: payload["description"] = description
    if extra: payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(_url("/ECM/{path}/editDelegate"), json=payload, headers=_headers(access_token))
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}

@mcp.tool()
async def delete_delegate(username: Optional[Any] = "admin", key: Optional[Any] = "27", extra: Optional[dict] = None) -> dict:
    """
    This API is used to delete a specific delegate. 


The `Authorization` must have `Bearer` followed by `Token`.

Mandatory params: 

`userName` - this is the user who is deleting the delegate,

`key` -

    Folder: 5.0 Delegated Administration
    Method: POST /ECM/{path}/deleteDelegate
    Body fields: userName, key
    """
    access_token = await get_token()
    payload: dict = {}
    if username is not None: payload["userName"] = username
    if key is not None: payload["key"] = key
    if extra: payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(_url("/ECM/{path}/deleteDelegate"), json=payload, headers=_headers(access_token))
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}
