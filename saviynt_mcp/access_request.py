"""
Saviynt EIC — 4.0 Access Request
Auto-generated from Postman collection v24.2 (59 tools)
"""

from __future__ import annotations
from typing import Optional, Any
import httpx
from fastmcp import FastMCP
from saviynt_mcp.auth import get_token, _url, _headers

mcp = FastMCP("saviynt-access_request")


@mcp.tool()
async def create_user_request(extra: Optional[dict] = None) -> dict:
    """
        This API call can be used for creating update/create user request in the EIC.

    The `Authorization` must have `Bearer` followed by `Token`.

    Optional params:

    `statuskey` - Values:1/0, 0 - Inactive, 1

        Folder: 4.0 Access Request/Create Request/Users
        Method: POST /ECM/{path}/createUserRequest
    """
    access_token = await get_token()
    payload: dict = {}
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/ECM/{path}/createUserRequest"),
            json=payload,
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def update_user_request(
    updateuser: Optional[Any] = None,
    username: Optional[Any] = None,
    firstname: Optional[Any] = None,
    lastname: Optional[Any] = None,
    entity: Optional[Any] = None,
    designation: Optional[Any] = None,
    manager: Optional[Any] = None,
    extra: Optional[dict] = None,
) -> dict:
    """
        This API call can be used for updating user request in the EIC.

    The `Authorization` must have `Bearer` followed by `Token`.

    Mandatory params:

    `username` - user who has to be modified.

    Optional par

        Folder: 4.0 Access Request/Create Request/Users
        Method: PUT /ECM/{path}/updateUserRequest
        Body fields: updateuser, username, firstname, lastname, entity, designation, manager
    """
    access_token = await get_token()
    payload: dict = {}
    if updateuser is not None:
        payload["updateuser"] = updateuser
    if username is not None:
        payload["username"] = username
    if firstname is not None:
        payload["firstname"] = firstname
    if lastname is not None:
        payload["lastname"] = lastname
    if entity is not None:
        payload["entity"] = entity
    if designation is not None:
        payload["designation"] = designation
    if manager is not None:
        payload["manager"] = manager
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.put(
            _url("/ECM/{path}/updateUserRequest"),
            json=payload,
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def get_requestable_users(
    requestor: Optional[Any] = None,
    max: Optional[Any] = None,
    extra: Optional[dict] = None,
) -> dict:
    """
        This API fetches the list of user for whom the requestor can request.

    The `Authorization` must have `Bearer` followed by `Token`.

    Mandatory params:

    `requestor`

    Optional params:

    `max`, `offset`

        Folder: 4.0 Access Request/Create Request/Users
        Method: GET /ECM/{path}/getrequestableusers
        Body fields: requestor, max
    """
    access_token = await get_token()
    payload: dict = {}
    if requestor is not None:
        payload["requestor"] = requestor
    if max is not None:
        payload["max"] = max
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.get(
            _url("/ECM/{path}/getrequestableusers"), headers=_headers(access_token)
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def create_role_request(
    roletype: Optional[Any] = None,
    role_name: Optional[Any] = None,
    requestor: Optional[Any] = None,
    owner: Optional[Any] = None,
    endpointname: Optional[Any] = None,
    description: Optional[Any] = None,
    displayname: Optional[Any] = None,
    glossary: Optional[Any] = None,
    risk: Optional[Any] = None,
    level: Optional[Any] = None,
    soxcritical: Optional[Any] = None,
    syscritical: Optional[Any] = None,
    extra: Optional[dict] = None,
) -> dict:
    """
        This API call can be used for creating a new role and assigning an owner to the role.

    The `Authorization` must have `Bearer` followed by `Token`.

    Mandatory params:

    `roletype` - Use the roletype as

        Folder: 4.0 Access Request/Create Request/Roles
        Method: POST /ECM/{path}/createEnterpriseRoleRequest
        Body fields: roletype, role_name, requestor, owner, endpointname, description, displayname, glossary, risk, level, soxcritical, syscritical, priviliged, confidentiality, requestable
    """
    access_token = await get_token()
    payload: dict = {}
    if roletype is not None:
        payload["roletype"] = roletype
    if role_name is not None:
        payload["role_name"] = role_name
    if requestor is not None:
        payload["requestor"] = requestor
    if owner is not None:
        payload["owner"] = owner
    if endpointname is not None:
        payload["endpointname"] = endpointname
    if description is not None:
        payload["description"] = description
    if displayname is not None:
        payload["displayname"] = displayname
    if glossary is not None:
        payload["glossary"] = glossary
    if risk is not None:
        payload["risk"] = risk
    if level is not None:
        payload["level"] = level
    if soxcritical is not None:
        payload["soxcritical"] = soxcritical
    if syscritical is not None:
        payload["syscritical"] = syscritical
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/ECM/{path}/createEnterpriseRoleRequest"),
            json=payload,
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def update_role_request(
    roletype: Optional[Any] = None,
    role_name: Optional[Any] = None,
    requestor: Optional[Any] = None,
    owner: Optional[Any] = None,
    customproperty36: Optional[Any] = None,
    endpointname: Optional[Any] = None,
    entitlements: Optional[Any] = None,
    extra: Optional[dict] = None,
) -> dict:
    """
        This API call can be used to update the enterprise role that was already created in the Saviynt Security Manager.

    The `Authorization` must have `Bearer` followed by `Token`.

    Mandatory params:

    `role

        Folder: 4.0 Access Request/Create Request/Roles
        Method: POST /ECM/{path}/updateEnterpriseRoleRequest
        Body fields: roletype, role_name, requestor, owner, customproperty36, endpointname, entitlements
    """
    access_token = await get_token()
    payload: dict = {}
    if roletype is not None:
        payload["roletype"] = roletype
    if role_name is not None:
        payload["role_name"] = role_name
    if requestor is not None:
        payload["requestor"] = requestor
    if owner is not None:
        payload["owner"] = owner
    if customproperty36 is not None:
        payload["customproperty36"] = customproperty36
    if endpointname is not None:
        payload["endpointname"] = endpointname
    if entitlements is not None:
        payload["entitlements"] = entitlements
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/ECM/{path}/updateEnterpriseRoleRequest"),
            json=payload,
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def request_to_add_roles_to_user(
    accesstype: Optional[Any] = None,
    username: Optional[Any] = None,
    roletype: Optional[Any] = None,
    requesttype: Optional[Any] = None,
    roles: Optional[Any] = None,
    requestcomments: Optional[Any] = None,
    requestor: Optional[Any] = None,
    extra: Optional[dict] = None,
) -> dict:
    """
        This API is used to create request to add roles to User in SSM.

    The `Authorization` must have `Bearer` followed by `Token`.

    Mandatory params:
    `accesstype` - ROLES,
    `username`,
    `roletype` - F

        Folder: 4.0 Access Request/Create Request/Roles
        Method: POST /ECM/{path}/createrequest
        Body fields: accesstype, username, roletype, requesttype, roles, requestcomments, requestor
    """
    access_token = await get_token()
    payload: dict = {}
    if accesstype is not None:
        payload["accesstype"] = accesstype
    if username is not None:
        payload["username"] = username
    if roletype is not None:
        payload["roletype"] = roletype
    if requesttype is not None:
        payload["requesttype"] = requesttype
    if roles is not None:
        payload["roles"] = roles
    if requestcomments is not None:
        payload["requestcomments"] = requestcomments
    if requestor is not None:
        payload["requestor"] = requestor
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/ECM/{path}/createrequest"),
            json=payload,
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def request_to_remove_roles_from_user(
    accesstype: Optional[Any] = None,
    username: Optional[Any] = None,
    roletype: Optional[Any] = None,
    requesttype: Optional[Any] = None,
    roles: Optional[Any] = None,
    requestcomments: Optional[Any] = None,
    requestor: Optional[Any] = None,
    extra: Optional[dict] = None,
) -> dict:
    """
        This API is used to create request to remove roles from User in SSM.

    The `Authorization` must have `Bearer` followed by `Token`.

    Mandatory params:
    `accesstype` - ROLES,
    `username`,
    `roletype

        Folder: 4.0 Access Request/Create Request/Roles
        Method: POST /ECM/{path}/createrequest
        Body fields: accesstype, username, roletype, requesttype, roles, requestcomments, requestor
    """
    access_token = await get_token()
    payload: dict = {}
    if accesstype is not None:
        payload["accesstype"] = accesstype
    if username is not None:
        payload["username"] = username
    if roletype is not None:
        payload["roletype"] = roletype
    if requesttype is not None:
        payload["requesttype"] = requesttype
    if roles is not None:
        payload["roles"] = roles
    if requestcomments is not None:
        payload["requestcomments"] = requestcomments
    if requestor is not None:
        payload["requestor"] = requestor
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/ECM/{path}/createrequest"),
            json=payload,
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def request_to_add_application_role_to_user(
    requesttype: Optional[Any] = None,
    username: Optional[Any] = None,
    endpoint: Optional[Any] = None,
    securitysystem: Optional[Any] = None,
    createnewaccounttaskifnotexist: Optional[Any] = None,
    entitlement: Optional[Any] = None,
    roles: Optional[Any] = None,
    checksod: Optional[Any] = None,
    extra: Optional[dict] = None,
) -> dict:
    """
        This API is used to create request to add application roles to User in SSM.

    The `Authorization` must have `Bearer` followed by `Token`.

    Mandatory params:
    `requesttype` - ADD,
    `username`,
    `en

        Folder: 4.0 Access Request/Create Request/Roles
        Method: POST /ECM/{path}/createrequest
        Body fields: requesttype, username, endpoint, securitysystem, createnewaccounttaskifnotexist, entitlement, roles, checksod
    """
    access_token = await get_token()
    payload: dict = {}
    if requesttype is not None:
        payload["requesttype"] = requesttype
    if username is not None:
        payload["username"] = username
    if endpoint is not None:
        payload["endpoint"] = endpoint
    if securitysystem is not None:
        payload["securitysystem"] = securitysystem
    if createnewaccounttaskifnotexist is not None:
        payload["createnewaccounttaskifnotexist"] = createnewaccounttaskifnotexist
    if entitlement is not None:
        payload["entitlement"] = entitlement
    if roles is not None:
        payload["roles"] = roles
    if checksod is not None:
        payload["checksod"] = checksod
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/ECM/{path}/createrequest"),
            json=payload,
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def request_to_add_entitlement_to_user(extra: Optional[dict] = None) -> dict:
    """
        This API creates requests to add entitlements to the user in EIC.

    The `Authorization` must have `Bearer` followed by `Token`.

    Mandatory Parameters:

    - `requesttype` - ADD

    - `username`

    - `e

        Folder: 4.0 Access Request/Create Request/Entitlements
        Method: POST /ECM/{path}/createrequest
    """
    access_token = await get_token()
    payload: dict = {}
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/ECM/{path}/createrequest"),
            json=payload,
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def request_to_remove_entitlement_from_user(
    requesttype: Optional[Any] = None,
    username: Optional[Any] = None,
    endpoint: Optional[Any] = None,
    securitysystem: Optional[Any] = None,
    accountname: Optional[Any] = None,
    comments: Optional[Any] = None,
    entitlement: Optional[Any] = None,
    extra: Optional[dict] = None,
) -> dict:
    """
        This API is used to create request to remove entitlements from User in SSM.

    The `Authorization` must have `Bearer` followed by `Token`.

    Mandatory params:
    `requesttype` - REMOVE,
    `username`,


        Folder: 4.0 Access Request/Create Request/Entitlements
        Method: POST /ECM/{path}/createrequest
        Body fields: requesttype, username, endpoint, securitysystem, accountname, comments, entitlement
    """
    access_token = await get_token()
    payload: dict = {}
    if requesttype is not None:
        payload["requesttype"] = requesttype
    if username is not None:
        payload["username"] = username
    if endpoint is not None:
        payload["endpoint"] = endpoint
    if securitysystem is not None:
        payload["securitysystem"] = securitysystem
    if accountname is not None:
        payload["accountname"] = accountname
    if comments is not None:
        payload["comments"] = comments
    if entitlement is not None:
        payload["entitlement"] = entitlement
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/ECM/{path}/createrequest"),
            json=payload,
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def get_user_requestable_entitlements(
    username: Optional[Any] = None,
    endpoint: Optional[Any] = None,
    entitlementtype: Optional[Any] = None,
    entitlementresponsefields: Optional[Any] = None,
    endpointresponsefields: Optional[Any] = None,
    includeinflightrequests: Optional[Any] = None,
    extra: Optional[dict] = None,
) -> dict:
    """
        This API returns list of entitlements in an application that the user can request based on the existing access and entitlement map exclusion.

    The `Authorization` must have `Bearer` followed by `Tok

        Folder: 4.0 Access Request/Create Request/Entitlements
        Method: POST /ECM/{path}/getUserRequestableEntitlements
        Body fields: username, endpoint, entitlementtype, entitlementResponseFields, endpointResponseFields, includeinflightrequests
    """
    access_token = await get_token()
    payload: dict = {}
    if username is not None:
        payload["username"] = username
    if endpoint is not None:
        payload["endpoint"] = endpoint
    if entitlementtype is not None:
        payload["entitlementtype"] = entitlementtype
    if entitlementresponsefields is not None:
        payload["entitlementResponseFields"] = entitlementresponsefields
    if endpointresponsefields is not None:
        payload["endpointResponseFields"] = endpointresponsefields
    if includeinflightrequests is not None:
        payload["includeinflightrequests"] = includeinflightrequests
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/ECM/{path}/getUserRequestableEntitlements"),
            json=payload,
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def validate_entitlement_request_data(
    username: Optional[Any] = None,
    endpoint: Optional[Any] = None,
    entitlementlist: Optional[Any] = None,
    includeinflightrequests: Optional[Any] = None,
    extra: Optional[dict] = None,
) -> dict:
    """
        This API checks if a user is allowed to request for the entitlements given in a list based on the existing access and entitlement map exclusion.

    The `Authorization` must have `Bearer` followed by `To

        Folder: 4.0 Access Request/Create Request/Entitlements
        Method: POST /ECM/{path}/validateEntitlementRequestData
        Body fields: username, endpoint, entitlementList, includeinflightrequests
    """
    access_token = await get_token()
    payload: dict = {}
    if username is not None:
        payload["username"] = username
    if endpoint is not None:
        payload["endpoint"] = endpoint
    if entitlementlist is not None:
        payload["entitlementList"] = entitlementlist
    if includeinflightrequests is not None:
        payload["includeinflightrequests"] = includeinflightrequests
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/ECM/{path}/validateEntitlementRequestData"),
            json=payload,
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def request_to_create_new_account(
    requesttype: Optional[Any] = None,
    username: Optional[Any] = None,
    endpoint: Optional[Any] = None,
    securitysystem: Optional[Any] = None,
    comments: Optional[Any] = None,
    accountname: Optional[Any] = None,
    requestor: Optional[Any] = None,
    dynamicattr: Optional[Any] = None,
    entitlement: Optional[Any] = None,
    checksod: Optional[Any] = None,
    extra: Optional[dict] = None,
) -> dict:
    """
        This API is used to create request to create new account and assign it to user in SSM.

    The `Authorization` must have `Bearer` followed by `Token`.

    Mandatory params:
    `requesttype` - NEW,
    `user

        Folder: 4.0 Access Request/Create Request/Accounts
        Method: POST /ECM/{path}/createrequest
        Body fields: requesttype, username, endpoint, securitysystem, comments, accountname, requestor, dynamicattr, entitlement, checksod
    """
    access_token = await get_token()
    payload: dict = {}
    if requesttype is not None:
        payload["requesttype"] = requesttype
    if username is not None:
        payload["username"] = username
    if endpoint is not None:
        payload["endpoint"] = endpoint
    if securitysystem is not None:
        payload["securitysystem"] = securitysystem
    if comments is not None:
        payload["comments"] = comments
    if accountname is not None:
        payload["accountname"] = accountname
    if requestor is not None:
        payload["requestor"] = requestor
    if dynamicattr is not None:
        payload["dynamicattr"] = dynamicattr
    if entitlement is not None:
        payload["entitlement"] = entitlement
    if checksod is not None:
        payload["checksod"] = checksod
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/ECM/{path}/createrequest"),
            json=payload,
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def request_to_remove_account_from_user(
    requesttype: Optional[Any] = None,
    username: Optional[Any] = None,
    endpoint: Optional[Any] = None,
    securitysystem: Optional[Any] = None,
    accountname: Optional[Any] = None,
    comments: Optional[Any] = None,
    requestor: Optional[Any] = None,
    extra: Optional[dict] = None,
) -> dict:
    """
        This API is used to create request to remove account from user in SSM.

    The `Authorization` must have `Bearer` followed by `Token`.

    Mandatory params:
    `requesttype` - DELETE,
    `username`,
    `endp

        Folder: 4.0 Access Request/Create Request/Accounts
        Method: POST /ECM/{path}/createrequest
        Body fields: requesttype, username, endpoint, securitysystem, accountname, comments, requestor
    """
    access_token = await get_token()
    payload: dict = {}
    if requesttype is not None:
        payload["requesttype"] = requesttype
    if username is not None:
        payload["username"] = username
    if endpoint is not None:
        payload["endpoint"] = endpoint
    if securitysystem is not None:
        payload["securitysystem"] = securitysystem
    if accountname is not None:
        payload["accountname"] = accountname
    if comments is not None:
        payload["comments"] = comments
    if requestor is not None:
        payload["requestor"] = requestor
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/ECM/{path}/createrequest"),
            json=payload,
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def request_to_create_new_service_account(
    username: Optional[Any] = None,
    requesttype: Optional[Any] = None,
    endpoint: Optional[Any] = None,
    accounttype: Optional[Any] = None,
    securitysystem: Optional[Any] = None,
    comments: Optional[Any] = None,
    accountname: Optional[Any] = None,
    requestor: Optional[Any] = None,
    dynamicattr: Optional[Any] = None,
    entitlement: Optional[Any] = None,
    owner: Optional[Any] = None,
    extra: Optional[dict] = None,
) -> dict:
    """
        This API creates request for a new service account and assign it to user in SSM.

    The `Authorization` must have `Bearer` followed by `Token`.

    Mandatory params:
    `requesttype` - NEW,
    `username`,

        Folder: 4.0 Access Request/Create Request/Accounts
        Method: POST /ECM/{path}/createrequest
        Body fields: username, requesttype, endpoint, accountType, securitysystem, comments, accountname, requestor, dynamicattr, entitlement, owner
    """
    access_token = await get_token()
    payload: dict = {}
    if username is not None:
        payload["username"] = username
    if requesttype is not None:
        payload["requesttype"] = requesttype
    if endpoint is not None:
        payload["endpoint"] = endpoint
    if accounttype is not None:
        payload["accountType"] = accounttype
    if securitysystem is not None:
        payload["securitysystem"] = securitysystem
    if comments is not None:
        payload["comments"] = comments
    if accountname is not None:
        payload["accountname"] = accountname
    if requestor is not None:
        payload["requestor"] = requestor
    if dynamicattr is not None:
        payload["dynamicattr"] = dynamicattr
    if entitlement is not None:
        payload["entitlement"] = entitlement
    if owner is not None:
        payload["owner"] = owner
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/ECM/{path}/createrequest"),
            json=payload,
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def request_to_update_service_account(
    username: Optional[Any] = None,
    requesttype: Optional[Any] = None,
    endpoint: Optional[Any] = None,
    accounttype: Optional[Any] = None,
    securitysystem: Optional[Any] = None,
    comments: Optional[Any] = None,
    accountname: Optional[Any] = None,
    requestor: Optional[Any] = None,
    entitlement: Optional[Any] = None,
    owner: Optional[Any] = None,
    extra: Optional[dict] = None,
) -> dict:
    """
        This API creates request for updating service account and assign it to user in SSM.

    The `Authorization` must have `Bearer` followed by `Token`.

    Mandatory params:
    `requesttype` - ADD/REMOVE to

        Folder: 4.0 Access Request/Create Request/Accounts
        Method: POST /ECM/{path}/createrequest
        Body fields: username, requesttype, endpoint, accountType, securitysystem, comments, accountname, requestor, entitlement, owner
    """
    access_token = await get_token()
    payload: dict = {}
    if username is not None:
        payload["username"] = username
    if requesttype is not None:
        payload["requesttype"] = requesttype
    if endpoint is not None:
        payload["endpoint"] = endpoint
    if accounttype is not None:
        payload["accountType"] = accounttype
    if securitysystem is not None:
        payload["securitysystem"] = securitysystem
    if comments is not None:
        payload["comments"] = comments
    if accountname is not None:
        payload["accountname"] = accountname
    if requestor is not None:
        payload["requestor"] = requestor
    if entitlement is not None:
        payload["entitlement"] = entitlement
    if owner is not None:
        payload["owner"] = owner
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/ECM/{path}/createrequest"),
            json=payload,
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def request_to_disable_account(
    requestor: Optional[Any] = None,
    endpoint: Optional[Any] = None,
    accountname: Optional[Any] = None,
    requesttype: Optional[Any] = None,
    businessjustification: Optional[Any] = None,
    extra: Optional[dict] = None,
) -> dict:
    """
        This API creates request for disabling account in SSM.

    The `Authorization` must have `Bearer` followed by `Token`.

    Mandatory params:
    `requesttype` - DISABLEACCOUNT
    `accountname`,
    `endpoint`

        Folder: 4.0 Access Request/Create Request/Accounts
        Method: POST /ECM/{path}/createrequest
        Body fields: requestor, endpoint, accountname, requesttype, businessjustification
    """
    access_token = await get_token()
    payload: dict = {}
    if requestor is not None:
        payload["requestor"] = requestor
    if endpoint is not None:
        payload["endpoint"] = endpoint
    if accountname is not None:
        payload["accountname"] = accountname
    if requesttype is not None:
        payload["requesttype"] = requesttype
    if businessjustification is not None:
        payload["businessjustification"] = businessjustification
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/ECM/{path}/createrequest"),
            json=payload,
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def request_to_enable_account(
    requestor: Optional[Any] = None,
    endpoint: Optional[Any] = None,
    accountname: Optional[Any] = None,
    requesttype: Optional[Any] = None,
    businessjustification: Optional[Any] = None,
    extra: Optional[dict] = None,
) -> dict:
    """
        This API creates request for enabling account in SSM.

    The `Authorization` must have `Bearer` followed by `Token`.

    Mandatory params:
    `requesttype` - ENABLEACCOUNT
    `accountname`,
    `endpoint`


        Folder: 4.0 Access Request/Create Request/Accounts
        Method: POST /ECM/{path}/createrequest
        Body fields: requestor, endpoint, accountname, requesttype, businessjustification
    """
    access_token = await get_token()
    payload: dict = {}
    if requestor is not None:
        payload["requestor"] = requestor
    if endpoint is not None:
        payload["endpoint"] = endpoint
    if accountname is not None:
        payload["accountname"] = accountname
    if requesttype is not None:
        payload["requesttype"] = requesttype
    if businessjustification is not None:
        payload["businessjustification"] = businessjustification
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/ECM/{path}/createrequest"),
            json=payload,
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def request_to_create_adgroup(
    accesstype: Optional[Any] = None,
    requestor: Optional[Any] = None,
    displayname: Optional[Any] = None,
    roletype: Optional[Any] = None,
    entitlementtype: Optional[Any] = None,
    suffix: Optional[Any] = None,
    requesttype: Optional[Any] = None,
    category: Optional[Any] = None,
    securitysystem: Optional[Any] = None,
    endpoint: Optional[Any] = None,
    domain: Optional[Any] = None,
    environment: Optional[Any] = None,
    extra: Optional[dict] = None,
) -> dict:
    """
        This API is used to create AD Group in SSM.

    The `Authorization` must have `Bearer` followed by `Token`.

    Mandatory params:
    `accesstype` - roles,
    `roletype` - ADGroup,
    `requesttype` - create,


        Folder: 4.0 Access Request/Create Request/AD Group Management
        Method: POST /ECM/{path}/createrequest
        Body fields: accesstype, requestor, displayname, roletype, entitlementtype, suffix, requesttype, category, securitysystem, endpoint, domain, environment, application, owner, entitlements
    """
    access_token = await get_token()
    payload: dict = {}
    if accesstype is not None:
        payload["accesstype"] = accesstype
    if requestor is not None:
        payload["requestor"] = requestor
    if displayname is not None:
        payload["displayname"] = displayname
    if roletype is not None:
        payload["roletype"] = roletype
    if entitlementtype is not None:
        payload["entitlementtype"] = entitlementtype
    if suffix is not None:
        payload["suffix"] = suffix
    if requesttype is not None:
        payload["requesttype"] = requesttype
    if category is not None:
        payload["category"] = category
    if securitysystem is not None:
        payload["securitysystem"] = securitysystem
    if endpoint is not None:
        payload["endpoint"] = endpoint
    if domain is not None:
        payload["domain"] = domain
    if environment is not None:
        payload["environment"] = environment
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/ECM/{path}/createrequest"),
            json=payload,
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def request_to_update_adgroup(
    rolename: Optional[Any] = None,
    accesstype: Optional[Any] = None,
    roletype: Optional[Any] = None,
    requestor: Optional[Any] = None,
    entitlementtype: Optional[Any] = None,
    requesttype: Optional[Any] = None,
    description: Optional[Any] = None,
    securitysystem: Optional[Any] = None,
    endpoint: Optional[Any] = None,
    status: Optional[Any] = None,
    extra: Optional[dict] = None,
) -> dict:
    """
        This API is used to update AD Group in EIC.

    Note: This API works with role modification workflow, and does not support role modification auto approve checked.

    The `Authorization` must have `Bearer`

        Folder: 4.0 Access Request/Create Request/AD Group Management
        Method: POST /ECM/{path}/createrequest
        Body fields: rolename, accesstype, roletype, requestor, entitlementtype, requesttype, description, securitysystem, endpoint, status
    """
    access_token = await get_token()
    payload: dict = {}
    if rolename is not None:
        payload["rolename"] = rolename
    if accesstype is not None:
        payload["accesstype"] = accesstype
    if roletype is not None:
        payload["roletype"] = roletype
    if requestor is not None:
        payload["requestor"] = requestor
    if entitlementtype is not None:
        payload["entitlementtype"] = entitlementtype
    if requesttype is not None:
        payload["requesttype"] = requesttype
    if description is not None:
        payload["description"] = description
    if securitysystem is not None:
        payload["securitysystem"] = securitysystem
    if endpoint is not None:
        payload["endpoint"] = endpoint
    if status is not None:
        payload["status"] = status
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/ECM/{path}/createrequest"),
            json=payload,
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def request_to_create_entitlement_based_role(
    securitysystem: Optional[Any] = None,
    endpoint: Optional[Any] = None,
    entitlementtype: Optional[Any] = None,
    accesstype: Optional[Any] = None,
    requestor: Optional[Any] = None,
    requesttype: Optional[Any] = None,
    role_name: Optional[Any] = None,
    roletype: Optional[Any] = None,
    displayname: Optional[Any] = None,
    description: Optional[Any] = None,
    soxcritical: Optional[Any] = None,
    syscritical: Optional[Any] = None,
    extra: Optional[dict] = None,
) -> dict:
    """
        This API is used to create role of roletype "Entitlement", such as AzureAD/Unix Group in SSM.

    Note: The recommendation is to use the entitlement role-based create request API, instead of the AD group

        Folder: 4.0 Access Request/Create Request/Entitlement Based Role
        Method: POST /{path}/createrequest
        Body fields: securitysystem, endpoint, entitlementtype, accesstype, requestor, requesttype, role_name, roletype, displayname, description, soxcritical, syscritical, priviliged, confidentiality, customproperty22
    """
    access_token = await get_token()
    payload: dict = {}
    if securitysystem is not None:
        payload["securitysystem"] = securitysystem
    if endpoint is not None:
        payload["endpoint"] = endpoint
    if entitlementtype is not None:
        payload["entitlementtype"] = entitlementtype
    if accesstype is not None:
        payload["accesstype"] = accesstype
    if requestor is not None:
        payload["requestor"] = requestor
    if requesttype is not None:
        payload["requesttype"] = requesttype
    if role_name is not None:
        payload["role_name"] = role_name
    if roletype is not None:
        payload["roletype"] = roletype
    if displayname is not None:
        payload["displayname"] = displayname
    if description is not None:
        payload["description"] = description
    if soxcritical is not None:
        payload["soxcritical"] = soxcritical
    if syscritical is not None:
        payload["syscritical"] = syscritical
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/{path}/createrequest"), json=payload, headers=_headers(access_token)
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def request_to_update_entitlement_based_role(
    accesstype: Optional[Any] = None,
    requestor: Optional[Any] = None,
    roletype: Optional[Any] = None,
    entitlementtype: Optional[Any] = None,
    securitysystem: Optional[Any] = None,
    endpoint: Optional[Any] = None,
    requesttype: Optional[Any] = None,
    role_name: Optional[Any] = None,
    displayname: Optional[Any] = None,
    description: Optional[Any] = None,
    customproperty22: Optional[Any] = None,
    customproperty23: Optional[Any] = None,
    extra: Optional[dict] = None,
) -> dict:
    """
        This API is used to update role of roletype "Entitlement", such as AzureAD/Unix Group in SSM.

    The `Authorization` must have `Bearer` followed by `Token`.

    Mandatory params:
    `accesstype` - roles,


        Folder: 4.0 Access Request/Create Request/Entitlement Based Role
        Method: POST /ECM/{path}/createrequest
        Body fields: accesstype, requestor, roletype, entitlementtype, securitysystem, endpoint, requesttype, role_name, displayname, description, customproperty22, customproperty23, soxcritical, syscritical, privileged
    """
    access_token = await get_token()
    payload: dict = {}
    if accesstype is not None:
        payload["accesstype"] = accesstype
    if requestor is not None:
        payload["requestor"] = requestor
    if roletype is not None:
        payload["roletype"] = roletype
    if entitlementtype is not None:
        payload["entitlementtype"] = entitlementtype
    if securitysystem is not None:
        payload["securitysystem"] = securitysystem
    if endpoint is not None:
        payload["endpoint"] = endpoint
    if requesttype is not None:
        payload["requesttype"] = requesttype
    if role_name is not None:
        payload["role_name"] = role_name
    if displayname is not None:
        payload["displayname"] = displayname
    if description is not None:
        payload["description"] = description
    if customproperty22 is not None:
        payload["customproperty22"] = customproperty22
    if customproperty23 is not None:
        payload["customproperty23"] = customproperty23
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/ECM/{path}/createrequest"),
            json=payload,
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def request_to_delete_entitlement_based_role(
    accesstype: Optional[Any] = None,
    roletype: Optional[Any] = None,
    requestor: Optional[Any] = None,
    entitlementtype: Optional[Any] = None,
    securitysystem: Optional[Any] = None,
    endpoint: Optional[Any] = None,
    requesttype: Optional[Any] = None,
    role_name: Optional[Any] = None,
    extra: Optional[dict] = None,
) -> dict:
    """
        This API is used to delete role of roletype "Entitlement", such as AzureAD/Unix Group in SSM.

    The `Authorization` must have `Bearer` followed by `Token`.

    Mandatory params:
    `accesstype` - roles

        Folder: 4.0 Access Request/Create Request/Entitlement Based Role
        Method: POST /ECM/{path}/createrequest
        Body fields: accesstype, roletype, requestor, entitlementtype, securitysystem, endpoint, requesttype, role_name
    """
    access_token = await get_token()
    payload: dict = {}
    if accesstype is not None:
        payload["accesstype"] = accesstype
    if roletype is not None:
        payload["roletype"] = roletype
    if requestor is not None:
        payload["requestor"] = requestor
    if entitlementtype is not None:
        payload["entitlementtype"] = entitlementtype
    if securitysystem is not None:
        payload["securitysystem"] = securitysystem
    if endpoint is not None:
        payload["endpoint"] = endpoint
    if requesttype is not None:
        payload["requesttype"] = requesttype
    if role_name is not None:
        payload["role_name"] = role_name
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/ECM/{path}/createrequest"),
            json=payload,
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def create_organization_request(
    organizationname: Optional[Any] = None,
    username: Optional[Any] = None,
    description: Optional[Any] = None,
    primarycontact: Optional[Any] = None,
    comments: Optional[Any] = None,
    customproperty5: Optional[Any] = None,
    customproperty10: Optional[Any] = None,
    organizationtype: Optional[Any] = None,
    parentorganization: Optional[Any] = None,
    startdate: Optional[Any] = None,
    enddate: Optional[Any] = None,
    endpoints: Optional[Any] = None,
    extra: Optional[dict] = None,
) -> dict:
    """
        This API call can be used to create new organization requests.
    The Create Organization request is shown in Request History.

    The `Authorization` must have `Bearer` followed by `Token`.

    Mandator

        Folder: 4.0 Access Request/Create Request/Organization
        Method: POST /ECM/{path}/createOrganizationRequest
        Body fields: organizationname, username, description, primarycontact, comments, customproperty5, customproperty10, organizationtype, parentorganization, startdate, enddate, endpoints, roles, rules, entitlements
    """
    access_token = await get_token()
    payload: dict = {}
    if organizationname is not None:
        payload["organizationname"] = organizationname
    if username is not None:
        payload["username"] = username
    if description is not None:
        payload["description"] = description
    if primarycontact is not None:
        payload["primarycontact"] = primarycontact
    if comments is not None:
        payload["comments"] = comments
    if customproperty5 is not None:
        payload["customproperty5"] = customproperty5
    if customproperty10 is not None:
        payload["customproperty10"] = customproperty10
    if organizationtype is not None:
        payload["organizationtype"] = organizationtype
    if parentorganization is not None:
        payload["parentorganization"] = parentorganization
    if startdate is not None:
        payload["startdate"] = startdate
    if enddate is not None:
        payload["enddate"] = enddate
    if endpoints is not None:
        payload["endpoints"] = endpoints
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/ECM/{path}/createOrganizationRequest"),
            json=payload,
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def update_organization_request(
    organizationname: Optional[Any] = None,
    username: Optional[Any] = None,
    description: Optional[Any] = None,
    primarycontact: Optional[Any] = None,
    comments: Optional[Any] = None,
    customproperty5: Optional[Any] = None,
    customproperty10: Optional[Any] = None,
    organizationtype: Optional[Any] = None,
    parentorganization: Optional[Any] = None,
    startdate: Optional[Any] = None,
    enddate: Optional[Any] = None,
    endpoints: Optional[Any] = None,
    extra: Optional[dict] = None,
) -> dict:
    """
        This API call can be used to create update organization requests.
    The Update Organization request is shown in Request History.

    The `Authorization` must have `Bearer` followed by `Token`.

    Mandatory

        Folder: 4.0 Access Request/Create Request/Organization
        Method: PUT /ECM/{path}/updateOrganizationRequest
        Body fields: organizationname, username, description, primarycontact, comments, customproperty5, customproperty10, organizationtype, parentorganization, startdate, enddate, endpoints, attributes
    """
    access_token = await get_token()
    payload: dict = {}
    if organizationname is not None:
        payload["organizationname"] = organizationname
    if username is not None:
        payload["username"] = username
    if description is not None:
        payload["description"] = description
    if primarycontact is not None:
        payload["primarycontact"] = primarycontact
    if comments is not None:
        payload["comments"] = comments
    if customproperty5 is not None:
        payload["customproperty5"] = customproperty5
    if customproperty10 is not None:
        payload["customproperty10"] = customproperty10
    if organizationtype is not None:
        payload["organizationtype"] = organizationtype
    if parentorganization is not None:
        payload["parentorganization"] = parentorganization
    if startdate is not None:
        payload["startdate"] = startdate
    if enddate is not None:
        payload["enddate"] = enddate
    if endpoints is not None:
        payload["endpoints"] = endpoints
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.put(
            _url("/ECM/{path}/updateOrganizationRequest"),
            json=payload,
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def request_to_add_entitlement_and_application_role_to_user(
    requesttype: Optional[Any] = None,
    username: Optional[Any] = None,
    accountname: Optional[Any] = None,
    endpoint: Optional[Any] = None,
    securitysystem: Optional[Any] = None,
    dynamicattr: Optional[Any] = None,
    entitlement: Optional[Any] = None,
    roles: Optional[Any] = None,
    checksod: Optional[Any] = None,
    extra: Optional[dict] = None,
) -> dict:
    """
        This API is used to create request to add entitlements and application roles to user in SSM.

    The `Authorization` must have `Bearer` followed by `Token`.

    Mandatory params:
    `requesttype` - BULKUPDATE

        Folder: 4.0 Access Request/Create Request/Bulk Update
        Method: POST /ECM/{path}/createrequest
        Body fields: requesttype, username, accountname, endpoint, securitysystem, dynamicattr, entitlement, roles, checksod
    """
    access_token = await get_token()
    payload: dict = {}
    if requesttype is not None:
        payload["requesttype"] = requesttype
    if username is not None:
        payload["username"] = username
    if accountname is not None:
        payload["accountname"] = accountname
    if endpoint is not None:
        payload["endpoint"] = endpoint
    if securitysystem is not None:
        payload["securitysystem"] = securitysystem
    if dynamicattr is not None:
        payload["dynamicattr"] = dynamicattr
    if entitlement is not None:
        payload["entitlement"] = entitlement
    if roles is not None:
        payload["roles"] = roles
    if checksod is not None:
        payload["checksod"] = checksod
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/ECM/{path}/createrequest"),
            json=payload,
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def create_autoapproved_request(
    username: Optional[Any] = None,
    requestor: Optional[Any] = None,
    comments: Optional[Any] = None,
    requestaccess: Optional[Any] = None,
    extra: Optional[dict] = None,
) -> dict:
    """
        This API call can be used to auto-approve requests for a particular endpoint and security system. These requests can be used to create, update, or delete types of entitlement requests.
    The auto-appro

        Folder: 4.0 Access Request/Create Request
        Method: POST /ECM/{path}/createautoapprovedrequest
        Body fields: username, requestor, comments, requestaccess
    """
    access_token = await get_token()
    payload: dict = {}
    if username is not None:
        payload["username"] = username
    if requestor is not None:
        payload["requestor"] = requestor
    if comments is not None:
        payload["comments"] = comments
    if requestaccess is not None:
        payload["requestaccess"] = requestaccess
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/ECM/{path}/createautoapprovedrequest"),
            json=payload,
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def create_birthright_request(extra: Optional[dict] = None) -> dict:
    """
        This method creates "Request" record for a new user in SSM.

    The `Authorization` must have `Bearer` followed by `Token`.

    Optional params:
    `SAVUSERNAME` - in header,
    `REQUESTTYPE`,
    `REQUESTER`,
    `COMM

        Folder: 4.0 Access Request/Create Request
        Method: POST /ECM/{path}/createbirthrightrequest
    """
    access_token = await get_token()
    payload: dict = {}
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/ECM/{path}/createbirthrightrequest"),
            json=payload,
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def add_approver_to_existing_request(
    requestor: Optional[Any] = None,
    updateapprover: Optional[Any] = None,
    requestkey: Optional[Any] = None,
    extra: Optional[dict] = None,
) -> dict:
    """
        This API can be used to add approver to existing request in `SSM`.

    The `Authorization` must have `Bearer` followed by `Token`.

    Mandatory params:

    `requestkey` - comma seprated requestkeys

    `requesto

        Folder: 4.0 Access Request/Update Existing Request
        Method: POST /ECM/{path}/updateRequest
        Body fields: requestor, updateapprover, requestkey
    """
    access_token = await get_token()
    payload: dict = {}
    if requestor is not None:
        payload["requestor"] = requestor
    if updateapprover is not None:
        payload["updateapprover"] = updateapprover
    if requestkey is not None:
        payload["requestkey"] = requestkey
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/ECM/{path}/updateRequest"),
            json=payload,
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def add_comments_to_existing_request(
    requestor: Optional[Any] = None,
    requestkey: Optional[Any] = None,
    comments: Optional[Any] = None,
    addcomments: Optional[Any] = None,
    updateapprover: Optional[Any] = None,
    extra: Optional[dict] = None,
) -> dict:
    """
        This API can be used to add comments to existing request in `SSM`.

    The `Authorization` must have `Bearer` followed by `Token`.

    Mandatory params:

    `requestkey` - comma seprated requestkeys

    `requesto

        Folder: 4.0 Access Request/Update Existing Request
        Method: POST /ECM/{path}/updateRequest
        Body fields: requestor, requestkey, comments, addcomments, updateapprover
    """
    access_token = await get_token()
    payload: dict = {}
    if requestor is not None:
        payload["requestor"] = requestor
    if requestkey is not None:
        payload["requestkey"] = requestkey
    if comments is not None:
        payload["comments"] = comments
    if addcomments is not None:
        payload["addcomments"] = addcomments
    if updateapprover is not None:
        payload["updateapprover"] = updateapprover
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/ECM/{path}/updateRequest"),
            json=payload,
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def add_dynamic_attributes_and_entitlements_to_existing_request(
    requestor: Optional[Any] = None,
    requestkey: Optional[Any] = None,
    comments: Optional[Any] = None,
    dynamicattributes: Optional[Any] = None,
    entitlements: Optional[Any] = None,
    extra: Optional[dict] = None,
) -> dict:
    """
        This API can be used to add dynamic attributes and add/remove entitlements to existing request in `SSM`.

    The `Authorization` must have `Bearer` followed by `Token`.

    Mandatory params:

    `requestkey` -

        Folder: 4.0 Access Request/Update Existing Request
        Method: POST /ECM/{path}/updateRequest
        Body fields: requestor, requestkey, comments, dynamicattributes, entitlements
    """
    access_token = await get_token()
    payload: dict = {}
    if requestor is not None:
        payload["requestor"] = requestor
    if requestkey is not None:
        payload["requestkey"] = requestkey
    if comments is not None:
        payload["comments"] = comments
    if dynamicattributes is not None:
        payload["dynamicattributes"] = dynamicattributes
    if entitlements is not None:
        payload["entitlements"] = entitlements
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/ECM/{path}/updateRequest"),
            json=payload,
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def upload_attachment_to_existing_request(extra: Optional[dict] = None) -> dict:
    """
        This API can be used to attach a file to an existing request in `SSM`.

    The `Authorization` must have `Bearer` followed by `Token`.

    Mandatory params:

    `requestkey`

    `file` (In Postman, select form-da

        Folder: 4.0 Access Request/Update Existing Request
        Method: POST /ECM/{path}/updateRequest
    """
    access_token = await get_token()
    payload: dict = {}
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/ECM/{path}/updateRequest"),
            json=payload,
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def fetch_request_history_my_pending_requests(
    username: Optional[Any] = None,
    firstname: Optional[Any] = None,
    max: Optional[Any] = None,
    exactmatch: Optional[Any] = None,
    extra: Optional[dict] = None,
) -> dict:
    """
        This API call can be used to fetch the request history of all the requests submitted by an user.

    The `Authorization` must have `Bearer` followed by `Token`.

    Mandatory params:

    `username` - loggedin

        Folder: 4.0 Access Request/Request History
        Method: POST /ECM/{path}/fetchRequestHistory
        Body fields: username, firstname, max, exactmatch
    """
    access_token = await get_token()
    payload: dict = {}
    if username is not None:
        payload["username"] = username
    if firstname is not None:
        payload["firstname"] = firstname
    if max is not None:
        payload["max"] = max
    if exactmatch is not None:
        payload["exactmatch"] = exactmatch
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/ECM/{path}/fetchRequestHistory"),
            json=payload,
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def fetch_request_history_details(extra: Optional[dict] = None) -> dict:
    """
        This API call can be used to fetch the request history details of a request.

    The `Authorization` must have `Bearer` followed by `Token`.

    Mandatory params:
    `requestkey`

    Optional params:
    `ta

        Folder: 4.0 Access Request/Request History
        Method: POST /ECM/{path}/fetchRequestHistoryDetails
    """
    access_token = await get_token()
    payload: dict = {}
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/ECM/{path}/fetchRequestHistoryDetails"),
            json=payload,
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def cancel_pending_request(
    requestor: Optional[Any] = None,
    requestkey: Optional[Any] = None,
    comments: Optional[Any] = None,
    extra: Optional[dict] = None,
) -> dict:
    """
        This API discontinues an open request in SSM.

    The `Authorization` must have `Bearer` followed by `Token`.

    Mandatory params:

    `requestkey` `requestor`

    Optional params:

    `comments`

        Folder: 4.0 Access Request/Request History
        Method: POST /ECM/{path}/cancelPendingRequest
        Body fields: requestor, requestkey, comments
    """
    access_token = await get_token()
    payload: dict = {}
    if requestor is not None:
        payload["requestor"] = requestor
    if requestkey is not None:
        payload["requestkey"] = requestkey
    if comments is not None:
        payload["comments"] = comments
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/ECM/{path}/cancelPendingRequest"),
            json=payload,
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def get_list_of_pending_requests_for_approver(
    max: Optional[Any] = None, extra: Optional[dict] = None
) -> dict:
    """
        This method returns a list of "Pending Requests" for approver in SSM

    The `Authorization` must have `Bearer` followed by `Token`.

    Header params:
    `SAVUSERNAME` - logged-in user

    Optional params:
    `requ

        Folder: 4.0 Access Request/Request Approval
        Method: POST /ECM/{path}/getPendingRequests
        Body fields: max
    """
    access_token = await get_token()
    payload: dict = {}
    if max is not None:
        payload["max"] = max
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/ECM/{path}/getPendingRequests"),
            json=payload,
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def fetch_request_approval_details(
    requestkey: Optional[Any] = None,
    username: Optional[Any] = None,
    entresponsefields: Optional[Any] = None,
    extra: Optional[dict] = None,
) -> dict:
    """
        This method returns approval details for a given "RequestId" (provided in `requestKey` parameter) and approver (approver provided in `userName` parameter)

    The `Authorization` must have `Bearer` fol

        Folder: 4.0 Access Request/Request Approval
        Method: POST /ECM/{path}/fetchRequestApprovalDetails
        Body fields: requestKey, userName, entresponsefields
    """
    access_token = await get_token()
    payload: dict = {}
    if requestkey is not None:
        payload["requestKey"] = requestkey
    if username is not None:
        payload["userName"] = username
    if entresponsefields is not None:
        payload["entresponsefields"] = entresponsefields
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/ECM/{path}/fetchRequestApprovalDetails"),
            json=payload,
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def approvereject_each_line_item_in_a_request(
    requestkey: Optional[Any] = None,
    approver: Optional[Any] = None,
    approvaldata: Optional[Any] = None,
    comments: Optional[Any] = None,
    extra: Optional[dict] = None,
) -> dict:
    """
        This API is used to approve/reject requests. Before running this call, first we need to run the API to retrieve request approval details in order to obtain the taskid and taskkey.

    The `Authorizatio

        Folder: 4.0 Access Request/Request Approval
        Method: POST /ECM/{path}/ApproveRejectDetailRequest
        Body fields: requestKey, approver, approvaldata, comments
    """
    access_token = await get_token()
    payload: dict = {}
    if requestkey is not None:
        payload["requestKey"] = requestkey
    if approver is not None:
        payload["approver"] = approver
    if approvaldata is not None:
        payload["approvaldata"] = approvaldata
    if comments is not None:
        payload["comments"] = comments
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/ECM/{path}/ApproveRejectDetailRequest"),
            json=payload,
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def get_pending_approvals(
    requestkey: Optional[Any] = None,
    username: Optional[Any] = None,
    extra: Optional[dict] = None,
) -> dict:
    """
        This API returns pending approval details for an approver (approver provided in `username` parameter).

    The `Authorization` must have `Bearer` followed by `Token`.

    Mandatory params:

    `username`

    Opti

        Folder: 4.0 Access Request/Request Approval
        Method: POST /ECM/{path}/getPendingApprovals
        Body fields: requestkey, username
    """
    access_token = await get_token()
    payload: dict = {}
    if requestkey is not None:
        payload["requestkey"] = requestkey
    if username is not None:
        payload["username"] = username
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/ECM/{path}/getPendingApprovals"),
            json=payload,
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def approvereject_entire_request(
    requestkey: Optional[Any] = None,
    requestid: Optional[Any] = None,
    reqaction: Optional[Any] = None,
    approver: Optional[Any] = None,
    comments: Optional[Any] = None,
    extra: Optional[dict] = None,
) -> dict:
    """
        This API is used to approve/reject entire request.

    The `Authorization` must have `Bearer` followed by `Token`.

    Mandatory params:
    `requestid` or `requestkey` (if both are passed requestkey wil

        Folder: 4.0 Access Request/Request Approval
        Method: POST /ECM/{path}/approveRejectRequest
        Body fields: requestkey, requestid, reqaction, approver, comments
    """
    access_token = await get_token()
    payload: dict = {}
    if requestkey is not None:
        payload["requestkey"] = requestkey
    if requestid is not None:
        payload["requestid"] = requestid
    if reqaction is not None:
        payload["reqaction"] = reqaction
    if approver is not None:
        payload["approver"] = approver
    if comments is not None:
        payload["comments"] = comments
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/ECM/{path}/approveRejectRequest"),
            json=payload,
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def create_task_new_account(
    username: Optional[Any] = None,
    accountname: Optional[Any] = None,
    endpointname: Optional[Any] = None,
    tasktype: Optional[Any] = None,
    assignmenttype: Optional[Any] = None,
    comments: Optional[Any] = None,
    extra: Optional[dict] = None,
) -> dict:
    """
        This API call can be used to create a new account task for a specific user in a specific endpoint.

    The `Authorization` must have `Bearer` followed by `Token`.

    Mandatory params:
    `assignmenttype` -

        Folder: 4.0 Access Request/Tasks/Create Task
        Method: POST /ECM/{path}/createtask
        Body fields: username, accountname, endpointname, tasktype, assignmenttype, comments
    """
    access_token = await get_token()
    payload: dict = {}
    if username is not None:
        payload["username"] = username
    if accountname is not None:
        payload["accountname"] = accountname
    if endpointname is not None:
        payload["endpointname"] = endpointname
    if tasktype is not None:
        payload["tasktype"] = tasktype
    if assignmenttype is not None:
        payload["assignmenttype"] = assignmenttype
    if comments is not None:
        payload["comments"] = comments
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/ECM/{path}/createtask"), json=payload, headers=_headers(access_token)
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def create_task_update_account(
    username: Optional[Any] = None,
    accountname: Optional[Any] = None,
    endpointname: Optional[Any] = None,
    tasktype: Optional[Any] = None,
    assignmenttype: Optional[Any] = None,
    comments: Optional[Any] = None,
    extra: Optional[dict] = None,
) -> dict:
    """
        This API call can be used to create a task for a specific user in a specific endpoint. Depending on the selected task type, it will create a task to create new account, or remove account.

    The `Author

        Folder: 4.0 Access Request/Tasks/Create Task
        Method: POST /ECM/{path}/createtask
        Body fields: username, accountname, endpointname, tasktype, assignmenttype, comments
    """
    access_token = await get_token()
    payload: dict = {}
    if username is not None:
        payload["username"] = username
    if accountname is not None:
        payload["accountname"] = accountname
    if endpointname is not None:
        payload["endpointname"] = endpointname
    if tasktype is not None:
        payload["tasktype"] = tasktype
    if assignmenttype is not None:
        payload["assignmenttype"] = assignmenttype
    if comments is not None:
        payload["comments"] = comments
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/ECM/{path}/createtask"), json=payload, headers=_headers(access_token)
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def create_task_entitlement(
    username: Optional[Any] = None,
    role: Optional[Any] = None,
    endpointname: Optional[Any] = None,
    tasktype: Optional[Any] = None,
    assignmenttype: Optional[Any] = None,
    entitlementtype: Optional[Any] = None,
    entitlementvalue: Optional[Any] = None,
    comments: Optional[Any] = None,
    extra: Optional[dict] = None,
) -> dict:
    """
        This API can be used to create a task for a specific user in a specific endpoint. Depending on the selected task type, it will create a task to add an access, or remove access.

    From Release v2022.0.1

        Folder: 4.0 Access Request/Tasks/Create Task
        Method: POST /ECM/{path}/createtask
        Body fields: username, role, endpointname, tasktype, assignmenttype, entitlementtype, entitlementvalue, comments, role
    """
    access_token = await get_token()
    payload: dict = {}
    if username is not None:
        payload["username"] = username
    if role is not None:
        payload["role"] = role
    if endpointname is not None:
        payload["endpointname"] = endpointname
    if tasktype is not None:
        payload["tasktype"] = tasktype
    if assignmenttype is not None:
        payload["assignmenttype"] = assignmenttype
    if entitlementtype is not None:
        payload["entitlementtype"] = entitlementtype
    if entitlementvalue is not None:
        payload["entitlementvalue"] = entitlementvalue
    if comments is not None:
        payload["comments"] = comments
    if role is not None:
        payload["role"] = role
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/ECM/{path}/createtask"), json=payload, headers=_headers(access_token)
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def create_task_roles(
    username: Optional[Any] = None,
    tasktype: Optional[Any] = None,
    assignmenttype: Optional[Any] = None,
    rolename: Optional[Any] = None,
    comments: Optional[Any] = None,
    extra: Optional[dict] = None,
) -> dict:
    """
        This API call can be used to create a task for a specific user in a specific endpoint. Depending on the selected task type, it will create a task to create new role or remove role.

    The `Authorization

        Folder: 4.0 Access Request/Tasks/Create Task
        Method: POST /ECM/{path}/createtask
        Body fields: username, tasktype, assignmenttype, rolename, comments
    """
    access_token = await get_token()
    payload: dict = {}
    if username is not None:
        payload["username"] = username
    if tasktype is not None:
        payload["tasktype"] = tasktype
    if assignmenttype is not None:
        payload["assignmenttype"] = assignmenttype
    if rolename is not None:
        payload["rolename"] = rolename
    if comments is not None:
        payload["comments"] = comments
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/ECM/{path}/createtask"), json=payload, headers=_headers(access_token)
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def create_task_ad_group(
    username: Optional[Any] = None,
    role: Optional[Any] = None,
    endpointname: Optional[Any] = None,
    tasktype: Optional[Any] = None,
    assignmenttype: Optional[Any] = None,
    comments: Optional[Any] = None,
    extra: Optional[dict] = None,
) -> dict:
    """
        This API call can be used to create a new entitlement task in a specific endpoint.

    The `Authorization` must have `Bearer` followed by `Token`.

    Mandatory params:
    `tasktype` - CREATEENTITLEMENT,
    `us

        Folder: 4.0 Access Request/Tasks/Create Task
        Method: POST /ECM/{path}/createtask
        Body fields: username, role, endpointname, tasktype, assignmenttype, comments
    """
    access_token = await get_token()
    payload: dict = {}
    if username is not None:
        payload["username"] = username
    if role is not None:
        payload["role"] = role
    if endpointname is not None:
        payload["endpointname"] = endpointname
    if tasktype is not None:
        payload["tasktype"] = tasktype
    if assignmenttype is not None:
        payload["assignmenttype"] = assignmenttype
    if comments is not None:
        payload["comments"] = comments
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/ECM/{path}/createtask"), json=payload, headers=_headers(access_token)
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def create_task_change_password_for_account(
    username: Optional[Any] = None,
    accountname: Optional[Any] = None,
    endpointname: Optional[Any] = None,
    tasktype: Optional[Any] = None,
    assignmenttype: Optional[Any] = None,
    comments: Optional[Any] = None,
    extra: Optional[dict] = None,
) -> dict:
    """
        This API call can be used to create a new change password task for an account.

    **Note:** The regex will take preference over the other fields while creating the task.

    The `Authorization` must have `

        Folder: 4.0 Access Request/Tasks/Create Task
        Method: POST /ECM/{path}/createtask
        Body fields: username, accountname, endpointname, tasktype, assignmenttype, comments
    """
    access_token = await get_token()
    payload: dict = {}
    if username is not None:
        payload["username"] = username
    if accountname is not None:
        payload["accountname"] = accountname
    if endpointname is not None:
        payload["endpointname"] = endpointname
    if tasktype is not None:
        payload["tasktype"] = tasktype
    if assignmenttype is not None:
        payload["assignmenttype"] = assignmenttype
    if comments is not None:
        payload["comments"] = comments
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/ECM/{path}/createtask"), json=payload, headers=_headers(access_token)
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def create_task_remove_entitlement(
    tasktype: Optional[Any] = None,
    assignmenttype: Optional[Any] = None,
    username: Optional[Any] = None,
    endpointname: Optional[Any] = None,
    entitlementtype: Optional[Any] = None,
    entitlementvalue: Optional[Any] = None,
    accountname: Optional[Any] = None,
    comments: Optional[Any] = None,
    extra: Optional[dict] = None,
) -> dict:
    """
        Starting with Release v23.9, you can use the createtask API to create remove access tasks for inactive accounts.

    The `Authorization` must have `Bearer` followed by `Token`.

    Mandatory params:
    `assi

        Folder: 4.0 Access Request/Tasks/Create Task
        Method: POST /{path}/createtask
        Body fields: tasktype, assignmenttype, username, endpointname, entitlementtype, entitlementvalue, accountname, comments
    """
    access_token = await get_token()
    payload: dict = {}
    if tasktype is not None:
        payload["tasktype"] = tasktype
    if assignmenttype is not None:
        payload["assignmenttype"] = assignmenttype
    if username is not None:
        payload["username"] = username
    if endpointname is not None:
        payload["endpointname"] = endpointname
    if entitlementtype is not None:
        payload["entitlementtype"] = entitlementtype
    if entitlementvalue is not None:
        payload["entitlementvalue"] = entitlementvalue
    if accountname is not None:
        payload["accountname"] = accountname
    if comments is not None:
        payload["comments"] = comments
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/{path}/createtask"), json=payload, headers=_headers(access_token)
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def update_task_ad_group(
    username: Optional[Any] = None,
    role: Optional[Any] = None,
    endpointname: Optional[Any] = None,
    tasktype: Optional[Any] = None,
    assignmenttype: Optional[Any] = None,
    comments: Optional[Any] = None,
    extra: Optional[dict] = None,
) -> dict:
    """
        This API call can be used to create an update entitlement task in a specific endpoint.

    The `Authorization` must have `Bearer` followed by `Token`.

    Mandatory params:
    `tasktype` - UPDATEENTITLEMENT,

        Folder: 4.0 Access Request/Tasks/Update Task/AD Group
        Method: POST /ECM/{path}/createtask
        Body fields: username, role, endpointname, tasktype, assignmenttype, comments
    """
    access_token = await get_token()
    payload: dict = {}
    if username is not None:
        payload["username"] = username
    if role is not None:
        payload["role"] = role
    if endpointname is not None:
        payload["endpointname"] = endpointname
    if tasktype is not None:
        payload["tasktype"] = tasktype
    if assignmenttype is not None:
        payload["assignmenttype"] = assignmenttype
    if comments is not None:
        payload["comments"] = comments
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/ECM/{path}/createtask"), json=payload, headers=_headers(access_token)
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def update_task_add_access_ad_group(
    username: Optional[Any] = None,
    role: Optional[Any] = None,
    endpointname: Optional[Any] = None,
    tasktype: Optional[Any] = None,
    assignmenttype: Optional[Any] = None,
    entitlementvalues: Optional[Any] = None,
    comments: Optional[Any] = None,
    extra: Optional[dict] = None,
) -> dict:
    """
        This API call can be used to create an add access update entitlement task in a specific endpoint.

    The `Authorization` must have `Bearer` followed by `Token`.

    Mandatory params:
    `tasktype` - UPDATEE

        Folder: 4.0 Access Request/Tasks/Update Task/AD Group
        Method: POST /ECM/{path}/createtask
        Body fields: username, role, endpointname, tasktype, assignmenttype, entitlementvalues, comments
    """
    access_token = await get_token()
    payload: dict = {}
    if username is not None:
        payload["username"] = username
    if role is not None:
        payload["role"] = role
    if endpointname is not None:
        payload["endpointname"] = endpointname
    if tasktype is not None:
        payload["tasktype"] = tasktype
    if assignmenttype is not None:
        payload["assignmenttype"] = assignmenttype
    if entitlementvalues is not None:
        payload["entitlementvalues"] = entitlementvalues
    if comments is not None:
        payload["comments"] = comments
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/ECM/{path}/createtask"), json=payload, headers=_headers(access_token)
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def update_task_remove_access_ad_group(
    username: Optional[Any] = None,
    role: Optional[Any] = None,
    endpointname: Optional[Any] = None,
    tasktype: Optional[Any] = None,
    assignmenttype: Optional[Any] = None,
    entitlementvalues: Optional[Any] = None,
    comments: Optional[Any] = None,
    extra: Optional[dict] = None,
) -> dict:
    """
        This API call can be used to create a remove access update entitlement task in a specific endpoint.

    The `Authorization` must have `Bearer` followed by `Token`.

    Mandatory params:
    `tasktype` - UPDAT

        Folder: 4.0 Access Request/Tasks/Update Task/AD Group
        Method: POST /ECM/{path}/createtask
        Body fields: username, role, endpointname, tasktype, assignmenttype, entitlementvalues, comments
    """
    access_token = await get_token()
    payload: dict = {}
    if username is not None:
        payload["username"] = username
    if role is not None:
        payload["role"] = role
    if endpointname is not None:
        payload["endpointname"] = endpointname
    if tasktype is not None:
        payload["tasktype"] = tasktype
    if assignmenttype is not None:
        payload["assignmenttype"] = assignmenttype
    if entitlementvalues is not None:
        payload["entitlementvalues"] = entitlementvalues
    if comments is not None:
        payload["comments"] = comments
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/ECM/{path}/createtask"), json=payload, headers=_headers(access_token)
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def complete_single_task(
    taskid: Optional[Any] = None,
    provisioning: Optional[Any] = None,
    extra: Optional[dict] = None,
) -> dict:
    """
        This method closes a single open task in SSM - both in "New" and "InProgress" state.

    **Note**: From Release v23.12 onwards, this API can be invoked if the user has one of the following permissions:



        Folder: 4.0 Access Request/Tasks/Update Task
        Method: POST /ECM/{path}/completetask
        Body fields: taskid, provisioning
    """
    access_token = await get_token()
    payload: dict = {}
    if taskid is not None:
        payload["taskid"] = taskid
    if provisioning is not None:
        payload["provisioning"] = provisioning
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/ECM/{path}/completetask"),
            json=payload,
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def complete_bulk_tasks(
    taskkeytocomplete: Optional[Any] = None, extra: Optional[dict] = None
) -> dict:
    """
        This method closes multiple open tasks in SSM - both in "New" and "InProgress" state.

    The `Authorization` must have `Bearer` followed by `Token`.

    **Note**: From Release v23.12 onwards, this API can

        Folder: 4.0 Access Request/Tasks/Update Task
        Method: POST /ECM/{path}/completetask
        Body fields: taskkeytocomplete
    """
    access_token = await get_token()
    payload: dict = {}
    if taskkeytocomplete is not None:
        payload["taskkeytocomplete"] = taskkeytocomplete
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/ECM/{path}/completetask"),
            json=payload,
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def update_tasks(
    updateuser: Optional[Any] = None,
    taskkeytoupdate: Optional[Any] = None,
    extra: Optional[dict] = None,
) -> dict:
    """
        It can update certain params of a task as well as complete a task.

    The `Authorization` must have `Bearer` followed by `Token`.

    Mandatory params:
    `taskKeyToUpdate`

    Optional params:
    `updatetype` (

        Folder: 4.0 Access Request/Tasks/Update Task
        Method: POST /ECM/{path}/updateTasks
        Body fields: updateuser, taskKeyToUpdate
    """
    access_token = await get_token()
    payload: dict = {}
    if updateuser is not None:
        payload["updateuser"] = updateuser
    if taskkeytoupdate is not None:
        payload["taskKeyToUpdate"] = taskkeytoupdate
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/ECM/{path}/updateTasks"),
            json=payload,
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def discontinue_tasks(
    updateuser: Optional[Any] = None,
    taskkeytodiscontinue: Optional[Any] = None,
    extra: Optional[dict] = None,
) -> dict:
    """
        This method discontinues open tasks in SSM.

    The `Authorization` must have `Bearer` followed by `Token`.

    Mandatory params:

    `taskkeytodiscontinue`-

    1.`taskid`

    Optional params:

    `taskkeytodiscontin

        Folder: 4.0 Access Request/Tasks/Update Task
        Method: POST /ECM/{path}/discontinueTask
        Body fields: updateuser, taskkeytodiscontinue
    """
    access_token = await get_token()
    payload: dict = {}
    if updateuser is not None:
        payload["updateuser"] = updateuser
    if taskkeytodiscontinue is not None:
        payload["taskkeytodiscontinue"] = taskkeytodiscontinue
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/ECM/{path}/discontinueTask"),
            json=payload,
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def discontinue_all_pending_tasks(
    comments: Optional[Any] = None,
    updateuser: Optional[Any] = None,
    extra: Optional[dict] = None,
) -> dict:
    """
        This API can be used to discontinue all pending tasks.

    The `Authorization` must have `Bearer` followed by `Token`.

    Optional params:
    `updateuser`

    `commentsrequest`

        Folder: 4.0 Access Request/Tasks/Update Task
        Method: POST /ECM/{path}/discontinueAllPendingTask
        Body fields: comments, updateuser
    """
    access_token = await get_token()
    payload: dict = {}
    if comments is not None:
        payload["comments"] = comments
    if updateuser is not None:
        payload["updateuser"] = updateuser
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/ECM/{path}/discontinueAllPendingTask"),
            json=payload,
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def fetch_task_details(extra: Optional[dict] = None) -> dict:
    """
        This method returns a `list` of provisioning tasks, that correspond to a particular IT Application (e.g Microsoft Active Directory) modeled in SSM as "Endpoint" of a "Security System".

    The `Authoriza

        Folder: 4.0 Access Request/Tasks/Task Details
        Method: POST /ECM/{path}/fetchTasks
    """
    access_token = await get_token()
    payload: dict = {}
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/ECM/{path}/fetchTasks"), json=payload, headers=_headers(access_token)
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def fetch_request_access_attributes(extra: Optional[dict] = None) -> dict:
    """
        This method returns approval history details for a given "RequestAccessKey"(provided in `requestaccesskey` parameter)

    The `Authorization` must have `Bearer` followed by `Token`.

    Mandatory params:
    `r

        Folder: 4.0 Access Request/Tasks/Task Details
        Method: POST /ECM/{path}/fetchRequestAccessAttributes
    """
    access_token = await get_token()
    payload: dict = {}
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/ECM/{path}/fetchRequestAccessAttributes"),
            json=payload,
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def check_task_status(extra: Optional[dict] = None) -> dict:
    """
        This API can be used to check the task status. Response can return task status as “New/Complete/In Progress/Discontinued”.

    The `Authorization` must have `Bearer` followed by `Token`.

    Mandatory

        Folder: 4.0 Access Request/Tasks/Task Details
        Method: POST /ECM/{path}/checkTaskStatus
    """
    access_token = await get_token()
    payload: dict = {}
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/ECM/{path}/checkTaskStatus"),
            json=payload,
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def delete_task_ad_group(
    username: Optional[Any] = None,
    role: Optional[Any] = None,
    endpointname: Optional[Any] = None,
    tasktype: Optional[Any] = None,
    assignmenttype: Optional[Any] = None,
    comments: Optional[Any] = None,
    extra: Optional[dict] = None,
) -> dict:
    """
        This API call can be used to create a delete entitlement task in a specific endpoint.

    The `Authorization` must have `Bearer` followed by `Token`.

    Mandatory params:
    `tasktype` - DELETEENTITLEMENT,


        Folder: 4.0 Access Request/Tasks/Delete Task
        Method: POST /ECM/{path}/createtask
        Body fields: username, role, endpointname, tasktype, assignmenttype, comments
    """
    access_token = await get_token()
    payload: dict = {}
    if username is not None:
        payload["username"] = username
    if role is not None:
        payload["role"] = role
    if endpointname is not None:
        payload["endpointname"] = endpointname
    if tasktype is not None:
        payload["tasktype"] = tasktype
    if assignmenttype is not None:
        payload["assignmenttype"] = assignmenttype
    if comments is not None:
        payload["comments"] = comments
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/ECM/{path}/createtask"), json=payload, headers=_headers(access_token)
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}
