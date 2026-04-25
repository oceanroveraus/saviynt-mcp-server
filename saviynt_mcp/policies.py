"""
Saviynt EIC — 15.0 Policies
Auto-generated from Postman collection v24.2 (8 tools - includes 4 User Update Rules)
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
    ruleid: Optional[Any] = None,
    rulename: Optional[Any] = None,
    ruletype: Optional[Any] = None,
    ruledescription: Optional[Any] = None,
    detective: Optional[Any] = None,
    birthright: Optional[Any] = None,
    removebirthrightaccess: Optional[Any] = None,
    status: Optional[Any] = None,
    conditions: Optional[Any] = None,
    actions: Optional[Any] = None,
    owners: Optional[Any] = None,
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


@mcp.tool()
async def fetch_user_update_rules(
    ruleid: Optional[Any] = None,
    offset: Optional[Any] = None,
    limit: Optional[Any] = None,
    rulename: Optional[Any] = None,
    status: Optional[Any] = None,
    extra: Optional[dict] = None,
) -> dict:
    """
    Starting with Release v24.5, you can use the REST API to either fetch a specific user update rule or all the user update rules from the target system.

    The `Authorization` must have `Bearer` followed by `Token`.

    - Use the `ruleId` parameter to fetch a specific user update rule
    - Filter the rules based on `status` and `rulename`

    Folder: 15.0 Policies/User Update Rules
    Method: GET /ECM/{path}/rules/userUpdate

    Query params: ruleId, offset, limit, rulename, status
    """
    access_token = await get_token()
    query_params: dict = {}
    if ruleid is not None:
        query_params["ruleId"] = ruleid
    if offset is not None:
        query_params["offset"] = offset
    if limit is not None:
        query_params["limit"] = limit
    if rulename is not None:
        query_params["rulename"] = rulename
    if status is not None:
        query_params["status"] = status

    url = _url("/ECM/api/v5/rules/userUpdate")
    logger.info(f"fetch_user_update_rules - URL: {url}")
    logger.info(f"fetch_user_update_rules - Query Params: {query_params}")

    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.get(
            url, params=query_params, headers=_headers(access_token)
        )

    logger.info(f"fetch_user_update_rules - Response Status: {resp.status_code}")
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def create_user_update_rules(
    rulename: Optional[Any] = None,
    ruledescription: Optional[Any] = None,
    ruletype: Optional[Any] = None,
    status: Optional[Any] = None,
    triggerEvent: Optional[Any] = None,
    invokeByDetective: Optional[Any] = None,
    conditions: Optional[Any] = None,
    actions: Optional[Any] = None,
    owners: Optional[Any] = None,
    extra: Optional[dict] = None,
) -> dict:
    """
    Starting with Release v24.5, you can use this REST API to create new user update rules.

    The `Authorization` must have `Bearer` followed by `Token`.

    User Update Rules trigger actions when user attributes are updated.

    Folder: 15.0 Policies/User Update Rules
    Method: POST /ECM/{path}/rules/userUpdate
    """
    access_token = await get_token()
    payload: dict = {}
    if rulename is not None:
        payload["ruleName"] = rulename
    if ruledescription is not None:
        payload["ruleDescription"] = ruledescription
    if ruletype is not None:
        payload["ruleType"] = ruletype
    if status is not None:
        payload["status"] = status
    if triggerEvent is not None:
        payload["triggerEvent"] = triggerEvent
    if invokeByDetective is not None:
        payload["invokeByDetective"] = invokeByDetective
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
            _url("/ECM/{path}/rules/userUpdate"),
            json=payload,
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def update_user_update_rules(
    ruleid: Optional[Any] = None,
    rulename: Optional[Any] = None,
    ruledescription: Optional[Any] = None,
    status: Optional[Any] = None,
    triggerEvent: Optional[Any] = None,
    invokeByDetective: Optional[Any] = None,
    conditions: Optional[Any] = None,
    actions: Optional[Any] = None,
    owners: Optional[Any] = None,
    extra: Optional[dict] = None,
) -> dict:
    """
    Starting with Release v24.5, you can use the REST API to update existing user update rules.

    The `Authorization` must have `Bearer` followed by `Token`.

    Folder: 15.0 Policies/User Update Rules
    Method: PUT /ECM/{path}/rules/userUpdate
    """
    access_token = await get_token()
    payload: dict = {}
    if ruleid is not None:
        payload["ruleId"] = ruleid
    if rulename is not None:
        payload["ruleName"] = rulename
    if ruledescription is not None:
        payload["ruleDescription"] = ruledescription
    if status is not None:
        payload["status"] = status
    if triggerEvent is not None:
        payload["triggerEvent"] = triggerEvent
    if invokeByDetective is not None:
        payload["invokeByDetective"] = invokeByDetective
    if conditions is not None:
        payload["conditions"] = conditions
    if actions is not None:
        payload["actions"] = actions
    if owners is not None:
        payload["owners"] = owners
    if extra:
        payload.update(extra)

    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.put(
            _url("/ECM/{path}/rules/userUpdate"),
            json=payload,
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def delete_user_update_rules(
    id: Optional[Any] = None, extra: Optional[dict] = None
) -> dict:
    """
    Starting with Release v24.5, you can use the REST API to delete inactive user update rules.

    The `Authorization` must have `Bearer` followed by `Token`.

    Note: You can only delete an inactive user update rule.

    Folder: 15.0 Policies/User Update Rules
    Method: DELETE /ECM/{path}/rules/userUpdate
    """
    access_token = await get_token()
    query_params: dict = {}
    if id is not None:
        query_params["id"] = id

    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.delete(
            _url("/ECM/{path}/rules/userUpdate"),
            params=query_params,
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}
