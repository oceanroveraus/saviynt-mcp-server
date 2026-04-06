"""
Saviynt EIC — 15.0 Policies
Auto-generated from Postman collection v24.2 (4 tools)
"""

from __future__ import annotations
from typing import Optional, Any
import httpx
import json
from fastmcp import FastMCP
from saviynt_mcp.auth import get_token, _url, _headers
from saviynt_mcp.logger import logger

mcp = FastMCP("saviynt-policies")


@mcp.tool()
async def fetch_technical_rules(
    offset: Optional[Any] = None,
    limit: Optional[Any] = None,
    rulename: Optional[Any] = None,
    extra: Optional[dict] = None,
) -> dict:
    """
        Starting with Release v23.11, you can use the REST API to fetch all the technical rules from the target system. Additionally, you can also perform the following actions:

    - Use the `ruleId` parameter

        Folder: 15.0 Policies
        Method: GET /ECM/{path}/rules/technical
    """
    access_token = await get_token()
    payload: dict = {}
    if extra:
        payload.update(extra)
    query_params: dict = {}
    if offset is not None:
        query_params["offset"] = offset
    if limit is not None:
        query_params["limit"] = limit
    if rulename is not None:
        query_params["rulename"] = rulename

    url = _url("/ECM/api/v5/rules/technical")
    logger.info(f"fetch_technical_rules - URL: {url}")
    logger.info(f"fetch_technical_rules - Query Params: {query_params}")
    logger.info(f"fetch_technical_rules - Headers: {_headers(access_token)}")

    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.get(
            url,
            params=query_params,
            headers=_headers(access_token),
        )

    logger.info(f"fetch_technical_rules - Response Status: {resp.status_code}")
    logger.info(f"fetch_technical_rules - Response Body: {resp.text[:500]}")

    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def create_technical_rules(
    ruleid: Optional[Any] = 0,
    rulename: Optional[Any] = "TESTRULEoct17",
    ruletype: Optional[Any] = 1,
    ruledescription: Optional[Any] = "Will use this to import rule using api",
    detective: Optional[Any] = True,
    birthright: Optional[Any] = True,
    removebirthrightaccess: Optional[Any] = True,
    status: Optional[Any] = "ACTIVE",
    conditions: Optional[Any] = [
        {
            "conditionType": "Basic",
            "closeBracket": "",
            "attribute": "username",
            "openBracket": "",
            "condition": "CONTAINS",
            "object": "Users",
            "objectValue": "dhruv",
            "nextCondition": "OR",
        },
        {
            "conditionType": "Basic",
            "closeBracket": "",
            "attribute": "lastname",
            "openBracket": "",
            "condition": "STARTS WITH",
            "object": "Users",
            "objectValue": "ra",
            "nextCondition": "AND",
        },
        {
            "conditionType": "Basic",
            "closeBracket": "",
            "attribute": "city",
            "openBracket": "",
            "condition": "IN",
            "object": "Users",
            "objectValue": "noida,banglore",
            "nextCondition": "",
        },
    ],
    actions: Optional[Any] = [
        {
            "organization": "",
            "objectAttribute": "Assign",
            "objectType": "EO_EP1",
            "object": "Account",
        },
        {
            "organization": "",
            "objectAttribute": "Assign",
            "objectType": "EO_EP1::EO_EP1_EntType",
            "object": "EO_EP1_ParentEnt1",
        },
    ],
    owners: Optional[Any] = [{"username": "100121", "rank": 1}],
    extra: Optional[dict] = None,
) -> dict:
    """
        Starting with Release v23.11, you can use this REST API to effortlessly create new technical rules.

    The `Authorization` must have `Bearer` followed by `Token`.

    **Mandatory params:**

    - `ruleName`
    -

        Folder: 15.0 Policies
        Method: POST /ECM/{path}/rules/technical
        Body fields: ruleId, ruleName, ruleType, ruleDescription, detective, birthright, removeBirthrightAccess, status, conditions, actions, owners
    """
    access_token = await get_token()
    payload: dict = {}
    if ruleid is not None:
        payload["ruleId"] = ruleid
    if rulename is not None:
        payload["ruleName"] = rulename
    if ruletype is not None:
        payload["ruleType"] = ruletype
    if ruledescription is not None:
        payload["ruleDescription"] = ruledescription
    if detective is not None:
        payload["detective"] = detective
    if birthright is not None:
        payload["birthright"] = birthright
    if removebirthrightaccess is not None:
        payload["removeBirthrightAccess"] = removebirthrightaccess
    if status is not None:
        payload["status"] = status
    if conditions is not None:
        payload["conditions"] = conditions
    if actions is not None:
        payload["actions"] = actions
    if owners is not None:
        payload["owners"] = owners
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/ECM/api/v5/rules/technical"),
            json=payload,
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def update_technical_rules(extra: Optional[dict] = None) -> dict:
    """
        Starting with Release v23.11, you can use the REST API to update the existing technical rules in a readable and organized manner.

    The `Authorization` must have `Bearer` followed by `Token`.

    **Mandat

        Folder: 15.0 Policies
        Method: PUT /ECM/{path}/rules/technical
    """
    access_token = await get_token()
    payload: dict = {}
    if extra:
        payload.update(extra)

    url = _url("/ECM/api/v5/rules/technical")
    logger.info(f"update_technical_rules - URL: {url}")
    logger.info(f"update_technical_rules - Payload: {payload}")
    logger.info(f"update_technical_rules - Headers: {_headers(access_token)}")

    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.put(
            url,
            json=payload,
            headers=_headers(access_token),
        )

    logger.info(f"update_technical_rules - Response Status: {resp.status_code}")
    logger.info(f"update_technical_rules - Response Body: {resp.text[:500]}")

    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def delete_technical_rules(
    id: Optional[Any] = None, extra: Optional[dict] = None
) -> dict:
    """
        Starting with Release v23.11, you can use the REST API to delete an inactive technical rules from the target system by specifying the `ruleId` parameter.

    **Note:**

    - You can only delete an inactive

        Folder: 15.0 Policies
        Method: DELETE /ECM/{path}/rules/technical
    """
    access_token = await get_token()
    payload: dict = {}
    if extra:
        payload.update(extra)
    query_params: dict = {}
    if id is not None:
        query_params["id"] = id

    url = _url("/ECM/api/v5/rules/technical")
    logger.info(f"delete_technical_rules - URL: {url}")
    logger.info(f"delete_technical_rules - Query Params: {query_params}")
    logger.info(f"delete_technical_rules - Headers: {_headers(access_token)}")

    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.delete(
            url, params=query_params, headers=_headers(access_token)
        )

    logger.info(f"delete_technical_rules - Response Status: {resp.status_code}")
    logger.info(f"delete_technical_rules - Response Body: {resp.text[:500]}")

    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}
