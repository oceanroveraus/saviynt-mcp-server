"""
Saviynt EIC — 7.0 Campaigns
Auto-generated from Postman collection v24.2 (28 tools)
"""
from __future__ import annotations
from typing import Optional, Any
import httpx
from fastmcp import FastMCP
from saviynt_mcp.auth import get_token, _url, _headers

mcp = FastMCP("saviynt-campaigns")

@mcp.tool()
async def fetch_campaign_list(certifierusername: Optional[Any] = "admin", max: Optional[Any] = "5", offset: Optional[Any] = "0", extra: Optional[dict] = None) -> dict:
    """
    This API returns list of all campaign's pending to be certified.

The `Authorization` must have `Bearer` followed by `Token`.

Mandatory params:

`certifierUsername`

Optional params:

`max`, `offset`

    Folder: 7.0 Campaigns/User Manager
    Method: POST /ECM/{path}/fetchCampaignList
    Body fields: certifierUsername, max, offset
    """
    access_token = await get_token()
    payload: dict = {}
    if certifierusername is not None: payload["certifierUsername"] = certifierusername
    if max is not None: payload["max"] = max
    if offset is not None: payload["offset"] = offset
    if extra: payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(_url("/ECM/{path}/fetchCampaignList"), json=payload, headers=_headers(access_token))
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}

@mcp.tool()
async def fetch_campaign_details(campaignid: Optional[Any] = "232", extra: Optional[dict] = None) -> dict:
    """
    This API return details of a particular campaign required for employee verification. 

The `Authorization` must have `Bearer` followed by `Token`.

Mandatory params:

`campaignId`

Optional params:

`

    Folder: 7.0 Campaigns/User Manager
    Method: POST /ECM/{path}/fetchCampaignDetails
    Body fields: campaignId
    """
    access_token = await get_token()
    payload: dict = {}
    if campaignid is not None: payload["campaignId"] = campaignid
    if extra: payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(_url("/ECM/{path}/fetchCampaignDetails"), json=payload, headers=_headers(access_token))
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}

@mcp.tool()
async def certify_user_manager_for_campaign(verifications: Optional[Any] = [{'campaignId': '228', 'certkey': '15575', 'employee': 'acook', 'verifier': 'dbailey', 'action': 'DOESNOTWORKFORME', 'comments': 'test comments for acook'}, {'campaignId': '228', 'certkey': '15576', 'employee': 'crichards', 'verifier': 'dbailey', 'action': 'WORKSFORME', 'comments': 'test comments for crichards'}], extra: Optional[dict] = None) -> dict:
    """
    This API will do employee verification for a particular campaign.

The `Authorization` must have `Bearer` followed by `Token`.

Mandatory params:

`verifications` - 
1. `campaignId`
2. `employee ` - c

    Folder: 7.0 Campaigns/User Manager
    Method: POST /ECM/{path}/certifyUserManagerforCampaign
    Body fields: verifications
    """
    access_token = await get_token()
    payload: dict = {}
    if verifications is not None: payload["verifications"] = verifications
    if extra: payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(_url("/ECM/{path}/certifyUserManagerforCampaign"), json=payload, headers=_headers(access_token))
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}

@mcp.tool()
async def fetch_account_entitlement_details(campaignid: Optional[Any] = "313", extra: Optional[dict] = None) -> dict:
    """
    This API returns user details, account-entitlement details of a particular campaign required for certify/revoke API. If last certified actions and last certified comments are configured during campaig

    Folder: 7.0 Campaigns/User Manager
    Method: POST /ECM/{path}/fetchCampaignAccEntDetails
    Body fields: campaignId
    """
    access_token = await get_token()
    payload: dict = {}
    if campaignid is not None: payload["campaignId"] = campaignid
    if extra: payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(_url("/ECM/{path}/fetchCampaignAccEntDetails"), json=payload, headers=_headers(access_token))
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}

@mcp.tool()
async def approve_reject_campaign_account_entitlement_details(campaignid: Optional[Any] = "1459", certkey: Optional[Any] = "6437", verifier: Optional[Any] = "admin", bulkupdate: Optional[Any] = "Y", bulkvalidations: Optional[Any] = "N", accounts: Optional[Any] = [{'accattkey': '28996', 'userattkey': '36892', 'certified': 'YES', 'comments': 'yash_approve123'}], entitlements: Optional[Any] = [{'accattkey': '28996', 'userattkey': '36892', 'entattkey': '38585', 'certified': 'YES'}], roles: Optional[Any] = [{'roleattkey': '11177', 'certified': 'YES', 'userattkey': '36892', 'accattkey': '28996', 'comments': 'APPROLECOMMENTS#$'}, {'roleattkey': '11178', 'certified': 'YES', 'userattkey': '36892', 'comments': 'ENTROLECOMMENTS#$'}, {'roleattkey': '11179', 'certified': 'YES', 'userattkey': '36892', 'comments': 'FiREROLECOMMENTS#$@'}], extra: Optional[dict] = None) -> dict:
    """
    This API is used to certify/revoke the user's access (account, entitlement) along with employment verification. When an approve or reject action is performed for a line item in a User Manager campaign

    Folder: 7.0 Campaigns/User Manager
    Method: POST /{path}/approverejectCampaignAccEntDetails
    Body fields: campaignid, certkey, verifier, bulkUpdate, bulkValidations, accounts, entitlements, roles
    """
    access_token = await get_token()
    payload: dict = {}
    if campaignid is not None: payload["campaignid"] = campaignid
    if certkey is not None: payload["certkey"] = certkey
    if verifier is not None: payload["verifier"] = verifier
    if bulkupdate is not None: payload["bulkUpdate"] = bulkupdate
    if bulkvalidations is not None: payload["bulkValidations"] = bulkvalidations
    if accounts is not None: payload["accounts"] = accounts
    if entitlements is not None: payload["entitlements"] = entitlements
    if roles is not None: payload["roles"] = roles
    if extra: payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(_url("/{path}/approverejectCampaignAccEntDetails"), json=payload, headers=_headers(access_token))
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}

@mcp.tool()
async def lock_campaign(campaignid: Optional[Any] = "227", verifier: Optional[Any] = "dbailey", extra: Optional[dict] = None) -> dict:
    """
    This API is used to lock campaign after validating whether campaign is completed or not.

The `Authorization` must have `Bearer` followed by `Token`.

Mandatory params:

`campaignId`,
`verifier`

Opti

    Folder: 7.0 Campaigns/User Manager
    Method: POST /ECM/{path}/lockCampaign
    Body fields: campaignId, verifier
    """
    access_token = await get_token()
    payload: dict = {}
    if campaignid is not None: payload["campaignId"] = campaignid
    if verifier is not None: payload["verifier"] = verifier
    if extra: payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(_url("/ECM/{path}/lockCampaign"), json=payload, headers=_headers(access_token))
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}

@mcp.tool()
async def reassign_usermanager_step_1_for_campaign(updateuser: Optional[Any] = "admin", campaignname: Optional[Any] = "Campaign_53", certificationname: Optional[Any] = "Campaign_53 - awsadmin (aws admin)", campaignid: Optional[Any] = "389", certkey: Optional[Any] = "68177", username: Optional[Any] = ['194481', '295474'], newassignee: Optional[Any] = "ahinton", comments: Optional[Any] = "certifier from API", extra: Optional[dict] = None) -> dict:
    """
    This API reassigns UserManager for Campaign at Employment Verification Stage in SSM.

The `Authorization` must have `Bearer` followed by `Token`.

Mandatory params:

`campaignname` or `campaignid`

`c

    Folder: 7.0 Campaigns/User Manager
    Method: POST /ECM/{path}/reassignUserManagerforCampaign
    Body fields: updateuser, campaignname, certificationname, campaignid, certkey, username, newassignee, comments
    """
    access_token = await get_token()
    payload: dict = {}
    if updateuser is not None: payload["updateuser"] = updateuser
    if campaignname is not None: payload["campaignname"] = campaignname
    if certificationname is not None: payload["certificationname"] = certificationname
    if campaignid is not None: payload["campaignid"] = campaignid
    if certkey is not None: payload["certkey"] = certkey
    if username is not None: payload["username"] = username
    if newassignee is not None: payload["newassignee"] = newassignee
    if comments is not None: payload["comments"] = comments
    if extra: payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(_url("/ECM/{path}/reassignUserManagerforCampaign"), json=payload, headers=_headers(access_token))
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}

@mcp.tool()
async def consult_usermanager_step_1_for_campaign(updateuser: Optional[Any] = "admin", campaignname: Optional[Any] = "Campaign_53", certificationname: Optional[Any] = "Campaign_53 - awsadmin (aws admin)", campaignid: Optional[Any] = "389", certkey: Optional[Any] = "68177", username: Optional[Any] = ['194481', '295474'], newassignee: Optional[Any] = "ahinton", comments: Optional[Any] = "certifier from API", extra: Optional[dict] = None) -> dict:
    """
    This API consults UserManager for Campaign at Employment Verification Stage in SSM.

The `Authorization` must have `Bearer` followed by `Token`.

Mandatory params:

`campaignname` or `campaignid`

`ce

    Folder: 7.0 Campaigns/User Manager
    Method: POST /ECM/{path}/consultUserManagerforCampaign
    Body fields: updateuser, campaignname, certificationname, campaignid, certkey, username, newassignee, comments
    """
    access_token = await get_token()
    payload: dict = {}
    if updateuser is not None: payload["updateuser"] = updateuser
    if campaignname is not None: payload["campaignname"] = campaignname
    if certificationname is not None: payload["certificationname"] = certificationname
    if campaignid is not None: payload["campaignid"] = campaignid
    if certkey is not None: payload["certkey"] = certkey
    if username is not None: payload["username"] = username
    if newassignee is not None: payload["newassignee"] = newassignee
    if comments is not None: payload["comments"] = comments
    if extra: payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(_url("/ECM/{path}/consultUserManagerforCampaign"), json=payload, headers=_headers(access_token))
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}

@mcp.tool()
async def consult_campaign_account_entitlement_details(updateuser: Optional[Any] = "admin", campaignname: Optional[Any] = "Campaign_46", certificationname: Optional[Any] = "Campaign_46 - awsadmin (aws admin)", campaignid: Optional[Any] = "390", certkey: Optional[Any] = "68179", newassignee: Optional[Any] = "ahinton", comments: Optional[Any] = "test2", accounts: Optional[Any] = [{'accattkey': '32740', 'userattkey': '57463', 'consultassociatedentitlements': 'false'}], entitlements: Optional[Any] = [{'accattkey': '32735', 'userattkey': '57451', 'entattkey': '38486'}], extra: Optional[dict] = None) -> dict:
    """
    This API consults User Manager for Campaign at Account and Access Certification Stage in SSM. 

The `Authorization` must have `Bearer` followed by `Token`.

Mandatory params:

`newassignee`

`campaign

    Folder: 7.0 Campaigns/User Manager
    Method: POST /ECM/{path}/consultCampaignAccEntDetails
    Body fields: updateuser, campaignname, certificationname, campaignid, certkey, newassignee, comments, accounts, entitlements
    """
    access_token = await get_token()
    payload: dict = {}
    if updateuser is not None: payload["updateuser"] = updateuser
    if campaignname is not None: payload["campaignname"] = campaignname
    if certificationname is not None: payload["certificationname"] = certificationname
    if campaignid is not None: payload["campaignid"] = campaignid
    if certkey is not None: payload["certkey"] = certkey
    if newassignee is not None: payload["newassignee"] = newassignee
    if comments is not None: payload["comments"] = comments
    if accounts is not None: payload["accounts"] = accounts
    if entitlements is not None: payload["entitlements"] = entitlements
    if extra: payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(_url("/ECM/{path}/consultCampaignAccEntDetails"), json=payload, headers=_headers(access_token))
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}

@mcp.tool()
async def reassign_certification_at_account_and_entitlement_level_copy(updateuser: Optional[Any] = "smorgan", campaignid: Optional[Any] = "10", certkey: Optional[Any] = "15", entitlements: Optional[Any] = [{'entattkey': '146'}], newassignee: Optional[Any] = "amackenzie", bulkupdate: Optional[Any] = "y", bulkvalidation: Optional[Any] = "y", comments: Optional[Any] = "reassigning from API", extra: Optional[dict] = None) -> dict:
    """
    This API reassigns accounts, roles, or entitlements to a different user or certifier. The associated users for accounts, roles, or entitlements that are being reassigned, must be certified in Step 1.


    Folder: 7.0 Campaigns/User Manager
    Method: POST /ECM/{path}//reAssignUserManagerStep2AccEntDetails
    Body fields: updateuser, campaignid, certkey, entitlements, newassignee, bulkupdate, bulkvalidation, comments
    """
    access_token = await get_token()
    payload: dict = {}
    if updateuser is not None: payload["updateuser"] = updateuser
    if campaignid is not None: payload["campaignid"] = campaignid
    if certkey is not None: payload["certkey"] = certkey
    if entitlements is not None: payload["entitlements"] = entitlements
    if newassignee is not None: payload["newassignee"] = newassignee
    if bulkupdate is not None: payload["bulkupdate"] = bulkupdate
    if bulkvalidation is not None: payload["bulkvalidation"] = bulkvalidation
    if comments is not None: payload["comments"] = comments
    if extra: payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(_url("/ECM/{path}//reAssignUserManagerStep2AccEntDetails"), json=payload, headers=_headers(access_token))
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}

@mcp.tool()
async def consult_entitlementowner_step_1_for_campaign(updateuser: Optional[Any] = "admin", campaignid: Optional[Any] = "66", certkey: Optional[Any] = "29299", campaignname: Optional[Any] = "EPICTemplateOwnerQ1Feb1", certificationname: Optional[Any] = "EPICTemplateOwnerQ1Feb1 - U013653 (Chandra Linsley)", newassignee: Optional[Any] = "1000012", comments: Optional[Any] = "Consulted via API", entitlements: Optional[Any] = ['T00274', 'T00010'], extra: Optional[dict] = None) -> dict:
    """
    This API consults Entitltment Owner for Campaign at Employment Verification Stage in SSM.

The `Authorization` must have `Bearer` followed by `Token`.

Mandatory params:

`campaignname` or `campaignid

    Folder: 7.0 Campaigns/Entitlement Owner
    Method: POST /ECM/{path}/consultEOforCampaign
    Body fields: updateuser, campaignid, certkey, campaignname, certificationname, newassignee, comments, entitlements
    """
    access_token = await get_token()
    payload: dict = {}
    if updateuser is not None: payload["updateuser"] = updateuser
    if campaignid is not None: payload["campaignid"] = campaignid
    if certkey is not None: payload["certkey"] = certkey
    if campaignname is not None: payload["campaignname"] = campaignname
    if certificationname is not None: payload["certificationname"] = certificationname
    if newassignee is not None: payload["newassignee"] = newassignee
    if comments is not None: payload["comments"] = comments
    if entitlements is not None: payload["entitlements"] = entitlements
    if extra: payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(_url("/ECM/{path}/consultEOforCampaign"), json=payload, headers=_headers(access_token))
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}

@mcp.tool()
async def consult_entitlementowner_step_2_for_campaign(updateuser: Optional[Any] = "admin", campaignname: Optional[Any] = "test_ent_acc_camp_2", certificationname: Optional[Any] = "test_ent_acc_camp_2 - awsadmin (firstnametest1 lastnametest1)", campaignid: Optional[Any] = "412", certkey: Optional[Any] = "136121", newassignee: Optional[Any] = "ahinton", comments: Optional[Any] = "certifier from API", accountentitlements: Optional[Any] = [{'entitlement': 'Ent1', 'accounts': ['saviyntUser03']}, {'entitlement': 'Accountant', 'accounts': ['Derekautoincrement']}], extra: Optional[dict] = None) -> dict:
    """
    This API consults Entitltment Owner for Campaign at Account and Access Certification Stage in SSM.

The `Authorization` must have `Bearer` followed by `Token`.

Mandatory params:

`campaignname` or `c

    Folder: 7.0 Campaigns/Entitlement Owner
    Method: POST /ECM/{path}/consultEOCampaignAccEntDetails
    Body fields: updateuser, campaignname, certificationname, campaignid, certkey, newassignee, comments, accountentitlements
    """
    access_token = await get_token()
    payload: dict = {}
    if updateuser is not None: payload["updateuser"] = updateuser
    if campaignname is not None: payload["campaignname"] = campaignname
    if certificationname is not None: payload["certificationname"] = certificationname
    if campaignid is not None: payload["campaignid"] = campaignid
    if certkey is not None: payload["certkey"] = certkey
    if newassignee is not None: payload["newassignee"] = newassignee
    if comments is not None: payload["comments"] = comments
    if accountentitlements is not None: payload["accountentitlements"] = accountentitlements
    if extra: payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(_url("/ECM/{path}/consultEOCampaignAccEntDetails"), json=payload, headers=_headers(access_token))
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}

@mcp.tool()
async def fetch_account_entitlement_details_1(campaignid: Optional[Any] = "313", verifier: Optional[Any] = "admin", certkey: Optional[Any] = "12892", max: Optional[Any] = "1", offset: Optional[Any] = "0", entitlementmax: Optional[Any] = "3", entitlementoffset: Optional[Any] = "0", accountmax: Optional[Any] = "2", accountoffset: Optional[Any] = "0", entitlement2max: Optional[Any] = "2", entitlement2offset: Optional[Any] = "0", extra: Optional[dict] = None) -> dict:
    """
    This API returns user details, account-entitlement details of a particular campaign required for certify/revoke API. If last certified actions and last certified comments are configured during campaig

    Folder: 7.0 Campaigns/Entitlement Owner
    Method: POST /ECM/{path}/fetchEntOwnerCampaignAccEntDetails
    Body fields: campaignId, verifier, certkey, max, offset, entitlementmax, entitlementoffset, accountmax, accountoffset, entitlement2max, entitlement2offset
    """
    access_token = await get_token()
    payload: dict = {}
    if campaignid is not None: payload["campaignId"] = campaignid
    if verifier is not None: payload["verifier"] = verifier
    if certkey is not None: payload["certkey"] = certkey
    if max is not None: payload["max"] = max
    if offset is not None: payload["offset"] = offset
    if entitlementmax is not None: payload["entitlementmax"] = entitlementmax
    if entitlementoffset is not None: payload["entitlementoffset"] = entitlementoffset
    if accountmax is not None: payload["accountmax"] = accountmax
    if accountoffset is not None: payload["accountoffset"] = accountoffset
    if entitlement2max is not None: payload["entitlement2max"] = entitlement2max
    if entitlement2offset is not None: payload["entitlement2offset"] = entitlement2offset
    if extra: payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(_url("/ECM/{path}/fetchEntOwnerCampaignAccEntDetails"), json=payload, headers=_headers(access_token))
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}

@mcp.tool()
async def fetch_entitlement_owner_campaign_details(campaignid: Optional[Any] = "282", extra: Optional[dict] = None) -> dict:
    """
    This API return details of a particular Entitlement Owner campaign in SSM.

The `Authorization` must have `Bearer` followed by `Token`.

Mandatory params:

`campaignId`

Optional params:

`max`

`offs

    Folder: 7.0 Campaigns/Entitlement Owner
    Method: POST /ECM/{path}/fetchEntOwnerCampaignDetails
    Body fields: campaignId
    """
    access_token = await get_token()
    payload: dict = {}
    if campaignid is not None: payload["campaignId"] = campaignid
    if extra: payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(_url("/ECM/{path}/fetchEntOwnerCampaignDetails"), json=payload, headers=_headers(access_token))
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}

@mcp.tool()
async def fetch_flat_response_entitlement_owner_campaign_details(campaignid: Optional[Any] = "322", certkey: Optional[Any] = "12903", max: Optional[Any] = "20", offset: Optional[Any] = "0", entitlementmax: Optional[Any] = "5", entitlementoffset: Optional[Any] = "0", extra: Optional[dict] = None) -> dict:
    """
    This API return flat details of a particular Entitlement Owner campaign in SSM. If last certified actions and last certified comments are configured during campaign creation, then it is displayed in t

    Folder: 7.0 Campaigns/Entitlement Owner
    Method: POST /ECM/{path}/getFlatResponseEntOwnerCampaignAccEntDetails
    Body fields: campaignId, certkey, max, offset, entitlementmax, entitlementoffset
    """
    access_token = await get_token()
    payload: dict = {}
    if campaignid is not None: payload["campaignId"] = campaignid
    if certkey is not None: payload["certkey"] = certkey
    if max is not None: payload["max"] = max
    if offset is not None: payload["offset"] = offset
    if entitlementmax is not None: payload["entitlementmax"] = entitlementmax
    if entitlementoffset is not None: payload["entitlementoffset"] = entitlementoffset
    if extra: payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(_url("/ECM/{path}/getFlatResponseEntOwnerCampaignAccEntDetails"), json=payload, headers=_headers(access_token))
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}

@mcp.tool()
async def lock_campaign_1(campaignid: Optional[Any] = "60", verifier: Optional[Any] = "admin02", certkey: Optional[Any] = "7250", extra: Optional[dict] = None) -> dict:
    """
    This API is used to lock campaign after validating whether Entitlement Owner campaign is completed or not.

The `Authorization` must have `Bearer` followed by `Token`.

Mandatory params:

`campaignId`

    Folder: 7.0 Campaigns/Entitlement Owner
    Method: POST /ECM/{path}/lockEntOwnerCampaign
    Body fields: campaignId, verifier, certkey
    """
    access_token = await get_token()
    payload: dict = {}
    if campaignid is not None: payload["campaignId"] = campaignid
    if verifier is not None: payload["verifier"] = verifier
    if certkey is not None: payload["certkey"] = certkey
    if extra: payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(_url("/ECM/{path}/lockEntOwnerCampaign"), json=payload, headers=_headers(access_token))
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}

@mcp.tool()
async def approve_reject_account_entitlement_details(campaignid: Optional[Any] = "75", certkey: Optional[Any] = "29305", verifier: Optional[Any] = "admin", bulkupdate: Optional[Any] = "Y", bulkvalidations: Optional[Any] = "N", approvecomment: Optional[Any] = "approveComment", rejectcomment: Optional[Any] = "rejectComment", doesnotbelongtomecomment: Optional[Any] = "doesNotBelongToMeComment", entitlements2: Optional[Any] = [{'action': 'APPROVED', 'entattkey': '1470605', 'ent2attkey': '1470616', 'comments': 'test3'}, {'action': 'REJECTED', 'entattkey': '1470605', 'ent2attkey': '1470617', 'comments': 'test3'}], extra: Optional[dict] = None) -> dict:
    """
    This API is used to certify/revoke the user's access (account, entitlement). When an approve or reject action is performed for a line item in an Entitlement Owner campaign, then only the latest commen

    Folder: 7.0 Campaigns/Entitlement Owner
    Method: POST /ECM/{path}/approverejectEntOwnerCampaignAccEntDetails
    Body fields: campaignid, certkey, verifier, bulkUpdate, bulkValidations, approveComment, rejectComment, doesNotBelongToMeComment, entitlements2
    """
    access_token = await get_token()
    payload: dict = {}
    if campaignid is not None: payload["campaignid"] = campaignid
    if certkey is not None: payload["certkey"] = certkey
    if verifier is not None: payload["verifier"] = verifier
    if bulkupdate is not None: payload["bulkUpdate"] = bulkupdate
    if bulkvalidations is not None: payload["bulkValidations"] = bulkvalidations
    if approvecomment is not None: payload["approveComment"] = approvecomment
    if rejectcomment is not None: payload["rejectComment"] = rejectcomment
    if doesnotbelongtomecomment is not None: payload["doesNotBelongToMeComment"] = doesnotbelongtomecomment
    if entitlements2 is not None: payload["entitlements2"] = entitlements2
    if extra: payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(_url("/ECM/{path}/approverejectEntOwnerCampaignAccEntDetails"), json=payload, headers=_headers(access_token))
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}

@mcp.tool()
async def certify_entitlement_owner_for_campaign(verifications: Optional[Any] = [{'campaignId': '313', 'entitlement': [{'entitlement': 'Analytics User', 'endpoint': 'Oracle DRM', 'action': 'approved'}], 'verifier': 'admin', 'certkey': '12892', 'action': 'decommissioned'}, {'campaignId': '314', 'entitlement': [{'entitlement': 'Analytics User', 'endpoint': 'Oracle DRM', 'action': 'approved'}], 'verifier': 'admin', 'certkey': '12894'}], extra: Optional[dict] = None) -> dict:
    """
    This API will do entitlement  verification for a particular campaign.

The `Authorization` must have `Bearer` followed by `Token`.

Mandatory params:

`verifications`

`camapignId`

`entitlement`
1. `

    Folder: 7.0 Campaigns/Entitlement Owner
    Method: POST /ECM/{path}/certifyEntOwnerforCampaign
    Body fields: verifications
    """
    access_token = await get_token()
    payload: dict = {}
    if verifications is not None: payload["verifications"] = verifications
    if extra: payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(_url("/ECM/{path}/certifyEntOwnerforCampaign"), json=payload, headers=_headers(access_token))
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}

@mcp.tool()
async def reassign_entitlement_owner_for_campaign(updateuser: Optional[Any] = "smorgan", campaignid: Optional[Any] = "10", certkey: Optional[Any] = "15", entitlements: Optional[Any] = [{'entattkey': '146'}], newassignee: Optional[Any] = "amackenzie", bulkupdate: Optional[Any] = "y", bulkvalidation: Optional[Any] = "y", comments: Optional[Any] = "reassigning from API", extra: Optional[dict] = None) -> dict:
    """
    This API reassigns Entitlement Owner for Campaign in SSM.

The `Authorization` must have `Bearer` followed by `Token`.

Mandatory params:

`campaignname` or `campaignid`(if both are passed then campai

    Folder: 7.0 Campaigns/Entitlement Owner
    Method: POST /ECM/{path}/reassignEntOwnerCampaignAccEnt
    Body fields: updateuser, campaignid, certkey, entitlements, newassignee, bulkupdate, bulkvalidation, comments
    """
    access_token = await get_token()
    payload: dict = {}
    if updateuser is not None: payload["updateuser"] = updateuser
    if campaignid is not None: payload["campaignid"] = campaignid
    if certkey is not None: payload["certkey"] = certkey
    if entitlements is not None: payload["entitlements"] = entitlements
    if newassignee is not None: payload["newassignee"] = newassignee
    if bulkupdate is not None: payload["bulkupdate"] = bulkupdate
    if bulkvalidation is not None: payload["bulkvalidation"] = bulkvalidation
    if comments is not None: payload["comments"] = comments
    if extra: payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(_url("/ECM/{path}/reassignEntOwnerCampaignAccEnt"), json=payload, headers=_headers(access_token))
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}

@mcp.tool()
async def reassign_certification_at_account_level(updateuser: Optional[Any] = "smorgan", campaignid: Optional[Any] = "10", certkey: Optional[Any] = "15", entitlements: Optional[Any] = [{'entattkey': '146'}], newassignee: Optional[Any] = "amackenzie", bulkupdate: Optional[Any] = "y", bulkvalidation: Optional[Any] = "y", comments: Optional[Any] = "reassigning from API", extra: Optional[dict] = None) -> dict:
    """
    This API reassigns accounts or child entitlements to a different user or certifier. The associated entitlements for accounts or child entitlements that are being reassigned, must be certified in Step 

    Folder: 7.0 Campaigns/Entitlement Owner
    Method: POST /ECM/{path}/reassignEntOwnerCampaignAccEntDetailsStep2
    Body fields: updateuser, campaignid, certkey, entitlements, newassignee, bulkupdate, bulkvalidation, comments
    """
    access_token = await get_token()
    payload: dict = {}
    if updateuser is not None: payload["updateuser"] = updateuser
    if campaignid is not None: payload["campaignid"] = campaignid
    if certkey is not None: payload["certkey"] = certkey
    if entitlements is not None: payload["entitlements"] = entitlements
    if newassignee is not None: payload["newassignee"] = newassignee
    if bulkupdate is not None: payload["bulkupdate"] = bulkupdate
    if bulkvalidation is not None: payload["bulkvalidation"] = bulkvalidation
    if comments is not None: payload["comments"] = comments
    if extra: payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(_url("/ECM/{path}/reassignEntOwnerCampaignAccEntDetailsStep2"), json=payload, headers=_headers(access_token))
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}

@mcp.tool()
async def fetch_account_entitlement_details_2(campaignid: Optional[Any] = "212", certkey: Optional[Any] = "37564", max: Optional[Any] = "5", offset: Optional[Any] = "0", extra: Optional[dict] = None) -> dict:
    """
    This API returns user details, account-entitlement details of a particular campaign required for certify/revoke API. If last certified actions and last certified comments are configured during campaig

    Folder: 7.0 Campaigns/Application Owner
    Method: POST /ECM/{path}/fetchAppOwnerCampaignAccEntDetails
    Body fields: campaignId, certkey, max, offset
    """
    access_token = await get_token()
    payload: dict = {}
    if campaignid is not None: payload["campaignId"] = campaignid
    if certkey is not None: payload["certkey"] = certkey
    if max is not None: payload["max"] = max
    if offset is not None: payload["offset"] = offset
    if extra: payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(_url("/ECM/{path}/fetchAppOwnerCampaignAccEntDetails"), json=payload, headers=_headers(access_token))
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}

@mcp.tool()
async def approve_reject_account_entitlement_details_1(campaignid: Optional[Any] = "305", certkey: Optional[Any] = "12877", verifier: Optional[Any] = "admin", accounts: Optional[Any] = [{'accattkey': '2019316', 'certified': 'No', 'comments': 'test2'}], entitlements: Optional[Any] = [{'accattkey': '2019316', 'certified': 'No', 'entattkey': '3534487', 'comments': 'test3'}], extra: Optional[dict] = None) -> dict:
    """
    This API is used to certify/revoke the user's access (account, entitlement). When an approve or reject action is performed for a line item in an Application Owner campaign, then only the latest commen

    Folder: 7.0 Campaigns/Application Owner
    Method: POST /ECM/{path}/approverejectAppOwnerCampaignAccEntDetails
    Body fields: campaignid, certkey, verifier, accounts, entitlements
    """
    access_token = await get_token()
    payload: dict = {}
    if campaignid is not None: payload["campaignid"] = campaignid
    if certkey is not None: payload["certkey"] = certkey
    if verifier is not None: payload["verifier"] = verifier
    if accounts is not None: payload["accounts"] = accounts
    if entitlements is not None: payload["entitlements"] = entitlements
    if extra: payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(_url("/ECM/{path}/approverejectAppOwnerCampaignAccEntDetails"), json=payload, headers=_headers(access_token))
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}

@mcp.tool()
async def lock_campaign_2(campaignid: Optional[Any] = "305", verifier: Optional[Any] = "admin", extra: Optional[dict] = None) -> dict:
    """
    This API is used to lock campaign after validating whether Application Owner campaign is completed or not.

The `Authorization` must have `Bearer` followed by `Token`.

Mandatory params:

`campaignId`

    Folder: 7.0 Campaigns/Application Owner
    Method: POST /ECM/{path}/lockApplicationOwnerCampaign
    Body fields: campaignId, verifier
    """
    access_token = await get_token()
    payload: dict = {}
    if campaignid is not None: payload["campaignId"] = campaignid
    if verifier is not None: payload["verifier"] = verifier
    if extra: payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(_url("/ECM/{path}/lockApplicationOwnerCampaign"), json=payload, headers=_headers(access_token))
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}

@mcp.tool()
async def consult_appowner_account_entitlement_details(updateuser: Optional[Any] = "admin", campaignname: Optional[Any] = "test_ent_acc_camp_2", certificationname: Optional[Any] = "test_ent_acc_camp_2 - awsadmin (firstnametest1 lastnametest1)", campaignid: Optional[Any] = "412", certkey: Optional[Any] = "136121", newassignee: Optional[Any] = "ahinton", comments: Optional[Any] = "certifier from API", accountentitlements: Optional[Any] = [{'entitlement': 'Ent1', 'accounts': ['saviyntUser03']}, {'entitlement': 'Accountant', 'accounts': ['Derekautoincrement']}], extra: Optional[dict] = None) -> dict:
    """
    This API consults Application Owner for Campaign at Account and Access Certification Stage in SSM.

The `Authorization` must have `Bearer` followed by `Token`.

Mandatory params:

`campaignname` or `c

    Folder: 7.0 Campaigns/Application Owner
    Method: POST /ECM/{path}/consultAppOwnerCampaignAccEntDetails
    Body fields: updateuser, campaignname, certificationname, campaignid, certkey, newassignee, comments, accountentitlements
    """
    access_token = await get_token()
    payload: dict = {}
    if updateuser is not None: payload["updateuser"] = updateuser
    if campaignname is not None: payload["campaignname"] = campaignname
    if certificationname is not None: payload["certificationname"] = certificationname
    if campaignid is not None: payload["campaignid"] = campaignid
    if certkey is not None: payload["certkey"] = certkey
    if newassignee is not None: payload["newassignee"] = newassignee
    if comments is not None: payload["comments"] = comments
    if accountentitlements is not None: payload["accountentitlements"] = accountentitlements
    if extra: payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(_url("/ECM/{path}/consultAppOwnerCampaignAccEntDetails"), json=payload, headers=_headers(access_token))
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}

@mcp.tool()
async def reassign_application_owner_for_campaign(campaignid: Optional[Any] = "12", certkey: Optional[Any] = "23", bulkupdate: Optional[Any] = "y", bulkconsultassociateddata: Optional[Any] = "n", bulkvalidation: Optional[Any] = "N", newassignee: Optional[Any] = "cgibson", reassigncomments: Optional[Any] = "Reassign Comment", accounts: Optional[Any] = [{'accattkey': '18'}], entitlements: Optional[Any] = [{'accattkey': '18', 'entattkey': '150'}], extra: Optional[dict] = None) -> dict:
    """
    This API reassigns Entitlement Owner for Campaign in SSM.

The `Authorization` must have `Bearer` followed by `Token`.

Mandatory params:

`campaignname` or `campaignid`(if both are passed then campai

    Folder: 7.0 Campaigns/Application Owner
    Method: POST /ECM/{path}/reAssignAppOwnerCampaignAccEntDetails
    Body fields: campaignid, certkey, bulkUpdate, bulkConsultAssociatedData, bulkValidation, newassignee, reassignComments, accounts, entitlements
    """
    access_token = await get_token()
    payload: dict = {}
    if campaignid is not None: payload["campaignid"] = campaignid
    if certkey is not None: payload["certkey"] = certkey
    if bulkupdate is not None: payload["bulkUpdate"] = bulkupdate
    if bulkconsultassociateddata is not None: payload["bulkConsultAssociatedData"] = bulkconsultassociateddata
    if bulkvalidation is not None: payload["bulkValidation"] = bulkvalidation
    if newassignee is not None: payload["newassignee"] = newassignee
    if reassigncomments is not None: payload["reassignComments"] = reassigncomments
    if accounts is not None: payload["accounts"] = accounts
    if entitlements is not None: payload["entitlements"] = entitlements
    if extra: payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(_url("/ECM/{path}/reAssignAppOwnerCampaignAccEntDetails"), json=payload, headers=_headers(access_token))
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}

@mcp.tool()
async def fetch_certification_list(certifierusername: Optional[Any] = "lmcneil", refreshprogress: Optional[Any] = "Y", status: Optional[Any] = "new,fullyexecuted,inprogress", max: Optional[Any] = "2", offset: Optional[Any] = "0", extra: Optional[dict] = None) -> dict:
    """
    This API returns list of all the certifications for a certifier.

The `Authorization` must have `Bearer` followed by `Token`.

Mandatory params:

`certifierUsername`

Optional params:

`certkey`

`cer

    Folder: 7.0 Campaigns
    Method: POST /ECM/{path}/fetchCertificationList
    Body fields: certifierUsername, refreshProgress, status, max, offset
    """
    access_token = await get_token()
    payload: dict = {}
    if certifierusername is not None: payload["certifierUsername"] = certifierusername
    if refreshprogress is not None: payload["refreshProgress"] = refreshprogress
    if status is not None: payload["status"] = status
    if max is not None: payload["max"] = max
    if offset is not None: payload["offset"] = offset
    if extra: payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(_url("/ECM/{path}/fetchCertificationList"), json=payload, headers=_headers(access_token))
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}

@mcp.tool()
async def discontinue_campaigns_and_certifications(campaignid: Optional[Any] = "12", verifier: Optional[Any] = "admin", extra: Optional[dict] = None) -> dict:
    """
    This API discontinues certification and campaign.

The `Authorization` must have `Bearer` followed by `Token`.

Mandatory params:

`campaignid`

`verifier`

Optional params:

`certkey`

    Folder: 7.0 Campaigns
    Method: POST /ECM/{path}/discontinueCampaign
    Body fields: campaignid, verifier
    """
    access_token = await get_token()
    payload: dict = {}
    if campaignid is not None: payload["campaignid"] = campaignid
    if verifier is not None: payload["verifier"] = verifier
    if extra: payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(_url("/ECM/{path}/discontinueCampaign"), json=payload, headers=_headers(access_token))
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}

@mcp.tool()
async def reassign_certification(certifierusername: Optional[Any] = "lmcneil", refreshprogress: Optional[Any] = "Y", status: Optional[Any] = "new,fullyexecuted,inprogress", max: Optional[Any] = "2", offset: Optional[Any] = "0", extra: Optional[dict] = None) -> dict:
    """
    This API is used to reassign certification to a different user or certifier. The user making this update must be an administrator, a campaign owner or its delegates.

Note: This is applicable only for

    Folder: 7.0 Campaigns
    Method: POST /ECM/{path}/reAssignCertification
    Body fields: certifierUsername, refreshProgress, status, max, offset
    """
    access_token = await get_token()
    payload: dict = {}
    if certifierusername is not None: payload["certifierUsername"] = certifierusername
    if refreshprogress is not None: payload["refreshProgress"] = refreshprogress
    if status is not None: payload["status"] = status
    if max is not None: payload["max"] = max
    if offset is not None: payload["offset"] = offset
    if extra: payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(_url("/ECM/{path}/reAssignCertification"), json=payload, headers=_headers(access_token))
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}
