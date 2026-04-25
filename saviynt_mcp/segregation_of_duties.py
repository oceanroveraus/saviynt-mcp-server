"""
Saviynt EIC — 8.0 Segregation of Duties
Auto-generated from Postman collection v24.2 (4 tools)
"""

from __future__ import annotations
from typing import Optional, Any
import httpx
from fastmcp import FastMCP
from saviynt_mcp.auth import get_token, _url, _headers

mcp = FastMCP("saviynt-segregation_of_duties")


@mcp.tool()
async def sod_evaluation_for_sap_functions(
    ruleset: Optional[Any] = None,
    saproles: Optional[Any] = None,
    newsaproles: Optional[Any] = None,
    endpoint: Optional[Any] = None,
    account: Optional[Any] = None,
    extra: Optional[dict] = None,
) -> dict:
    """
        This API can be used to evaluate SOD for new SAP role that is being requested for a user based on the selected ruleset. (If no ruleset is selected, it uses the default ruleset)

    Mandatory params:

    `sa

        Folder: 8.0 Segregation of Duties
        Method: POST /ECM/{path}/sapSODEvaluation
        Body fields: ruleset, sapRoles, newsapRoles, endpoint, account
    """
    access_token = await get_token()
    payload: dict = {}
    if ruleset is not None:
        payload["ruleset"] = ruleset
    if saproles is not None:
        payload["sapRoles"] = saproles
    if newsaproles is not None:
        payload["newsapRoles"] = newsaproles
    if endpoint is not None:
        payload["endpoint"] = endpoint
    if account is not None:
        payload["account"] = account
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/ECM/{path}/sapSODEvaluation"),
            json=payload,
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def sod_evaluation_for_non_sap_functions(
    user: Optional[Any] = None,
    entitlementjson: Optional[Any] = None,
    extra: Optional[dict] = None,
) -> dict:
    """
        This API can be used to evaluate SODs for entitlements with the same name.

    **Mandatory Parameters**:

    \* `user` - account name
    \* entitlement JSON

    StartFragment

    {

    "user": "soduser971",

    "ent

        Folder: 8.0 Segregation of Duties
        Method: POST /ECM/{path}/sodEvaluation
        Body fields: user, entitlementJSON
    """
    access_token = await get_token()
    payload: dict = {}
    if user is not None:
        payload["user"] = user
    if entitlementjson is not None:
        payload["entitlementJSON"] = entitlementjson
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/ECM/{path}/sodEvaluation"),
            json=payload,
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def add_mitigating_control_risk_account(
    mitigatingcontrol: Optional[Any] = None,
    ruleset: Optional[Any] = None,
    riskname: Optional[Any] = None,
    endpoint: Optional[Any] = None,
    account: Optional[Any] = None,
    startdate: Optional[Any] = None,
    enddate: Optional[Any] = None,
    approver: Optional[Any] = None,
    extra: Optional[dict] = None,
) -> dict:
    """
        This API can be used to create a mitigating control association for a user-account which has SOD violation.

    Mandatory params:

    `mitigatingControl` - Mitigating control name.

    `approver` - User name

        Folder: 8.0 Segregation of Duties
        Method: POST /ECM/{path}/addMCRiskAccount
        Body fields: mitigatingControl, ruleset, riskname, endpoint, account, startDate, endDate, approver
    """
    access_token = await get_token()
    payload: dict = {}
    if mitigatingcontrol is not None:
        payload["mitigatingControl"] = mitigatingcontrol
    if ruleset is not None:
        payload["ruleset"] = ruleset
    if riskname is not None:
        payload["riskname"] = riskname
    if endpoint is not None:
        payload["endpoint"] = endpoint
    if account is not None:
        payload["account"] = account
    if startdate is not None:
        payload["startDate"] = startdate
    if enddate is not None:
        payload["endDate"] = enddate
    if approver is not None:
        payload["approver"] = approver
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/ECM/{path}/addMCRiskAccount"),
            json=payload,
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def upload_sod_ruleset(extra: Optional[dict] = None) -> dict:
    """
        The **uploadSODRuleset** API uses the Ruleset upload file to import rulesets into the User Interface (UI).

    - The ruleset upload file exceeding the size of 10MB is not supported.

    - Use only .xls

        Folder: 8.0 Segregation of Duties
        Method: POST /{path}/uploadSODRuleset
    """
    access_token = await get_token()
    payload: dict = {}
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/{path}/uploadSODRuleset"),
            json=payload,
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}
