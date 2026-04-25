"""
Saviynt EIC — 2.0 Identity Administration
Auto-generated from Postman collection v24.2 (69 tools)
"""

from __future__ import annotations
from typing import Optional, Any
import httpx

from fastmcp import FastMCP
from saviynt_mcp.auth import get_token, _url, _headers
from saviynt_mcp.logger import logger

mcp = FastMCP("saviynt-identity_administration")


@mcp.tool()
async def create_user(
    username: Optional[Any] = None,
    firstname: Optional[Any] = None,
    startdate: Optional[Any] = None,
    enddate: Optional[Any] = None,
    statuskey: Optional[Any] = None,
    passwordexpired: Optional[Any] = None,
    enabled: Optional[Any] = None,
    accountexpired: Optional[Any] = None,
    accountlocked: Optional[Any] = None,
    allowpastdate: Optional[Any] = None,
    extra: Optional[dict] = None,
) -> dict:
    """
        This API onboard or create a new user.

    The `Authorization` must have `Bearer` followed by `Token`.

    Optional Parameters:

    `validateagainstpolicy` - Values: Y/N, default is Y. Checks for the password

        Folder: 2.0 Identity Administration/Users
        Method: POST /ECM/{path}/createUser
        Body fields: username, firstname, startdate, enddate, statuskey, passwordExpired, enabled, accountExpired, accountLocked, allowpastdate
    """
    access_token = await get_token()
    payload: dict = {}
    if username is not None:
        payload["username"] = username
    if firstname is not None:
        payload["firstname"] = firstname
    if startdate is not None:
        payload["startdate"] = startdate
    if enddate is not None:
        payload["enddate"] = enddate
    if statuskey is not None:
        payload["statuskey"] = statuskey
    if passwordexpired is not None:
        payload["passwordExpired"] = passwordexpired
    if enabled is not None:
        payload["enabled"] = enabled
    if accountexpired is not None:
        payload["accountExpired"] = accountexpired
    if accountlocked is not None:
        payload["accountLocked"] = accountlocked
    if allowpastdate is not None:
        payload["allowpastdate"] = allowpastdate
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/ECM/{path}/createUser"), json=payload, headers=_headers(access_token)
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def update_user(
    propertytosearch: Optional[Any] = None,
    firstname: Optional[Any] = None,
    preferedfirstname: Optional[Any] = None,
    lastname: Optional[Any] = None,
    middlename: Optional[Any] = None,
    email: Optional[Any] = None,
    employeetype: Optional[Any] = None,
    jobcodedesc: Optional[Any] = None,
    manager: Optional[Any] = None,
    statuskey: Optional[Any] = None,
    customproperty1: Optional[Any] = None,
    extra: Optional[dict] = None,
) -> dict:
    """
        This method updates a specific "user" record in SSM, based on the input parameter `username` of the relevant user.

    All the input parameters it requires are attributes which could be updated for the

        Folder: 2.0 Identity Administration/Users
        Method: POST /ECM/{path}/updateUser
        Body fields: propertytosearch, firstname, preferedFirstName, lastname, middlename, email, employeeType, jobcodedesc, manager, statuskey, customproperty1
    """
    access_token = await get_token()
    payload: dict = {}
    if propertytosearch is not None:
        payload["propertytosearch"] = propertytosearch
    if firstname is not None:
        payload["firstname"] = firstname
    if preferedfirstname is not None:
        payload["preferedFirstName"] = preferedfirstname
    if lastname is not None:
        payload["lastname"] = lastname
    if middlename is not None:
        payload["middlename"] = middlename
    if email is not None:
        payload["email"] = email
    if employeetype is not None:
        payload["employeeType"] = employeetype
    if jobcodedesc is not None:
        payload["jobcodedesc"] = jobcodedesc
    if manager is not None:
        payload["manager"] = manager
    if statuskey is not None:
        payload["statuskey"] = statuskey
    if customproperty1 is not None:
        payload["customproperty1"] = customproperty1
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/ECM/{path}/updateUser"), json=payload, headers=_headers(access_token)
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def bulk_upload_users(extra: Optional[dict] = None) -> dict:
    """
        This API creates and updates users using bulk upload.

    The `Authorization` must have `Bearer` followed by Token.

    **Mandatory Parameters**:

    - `file` - Provide the CSV file and select **file** as the

        Folder: 2.0 Identity Administration/Users
        Method: POST /ECM/{path}/uploadUserRequest
    """
    access_token = await get_token()
    payload: dict = {}
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/ECM/{path}/uploadUserRequest"),
            json=payload,
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def process_rules(
    jobidstoprocess: Optional[Any] = None,
    runzerodayrules: Optional[Any] = None,
    totaljobstorun: Optional[Any] = None,
    fetchroles: Optional[Any] = None,
    batchidentifier: Optional[Any] = None,
    extra: Optional[dict] = None,
) -> dict:
    """
        This API will process unprocessed data and will be evaulated as per the user update rules defined.

    The `Authorization` must have `Bearer` followed by `Token`.

    Optional params:

    `jobidstoprocess` - p

        Folder: 2.0 Identity Administration/Users
        Method: POST /ECM/api/processrules
        Body fields: jobidstoprocess, runzerodayrules, totaljobstorun, fetchroles, batchidentifier
    """
    access_token = await get_token()
    payload: dict = {}
    if jobidstoprocess is not None:
        payload["jobidstoprocess"] = jobidstoprocess
    if runzerodayrules is not None:
        payload["runzerodayrules"] = runzerodayrules
    if totaljobstorun is not None:
        payload["totaljobstorun"] = totaljobstorun
    if fetchroles is not None:
        payload["fetchroles"] = fetchroles
    if batchidentifier is not None:
        payload["batchidentifier"] = batchidentifier
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/ECM/api/processrules"), json=payload, headers=_headers(access_token)
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def get_user_details(
    filtercriteria: Optional[Any] = None,
    showsecurityanswers: Optional[Any] = None,
    extra: Optional[dict] = None,
) -> dict:
    """
        This method returns a `List` of Users in SSM.

    The `Authorization` must have `Bearer` followed by `Token`.

    Optional params:

    `username` - Specify the username for which you want to get the use

        Folder: 2.0 Identity Administration/Users
        Method: POST /ECM/{path}/getUser
        Body fields: filtercriteria, showsecurityanswers
    """
    access_token = await get_token()
    payload: dict = {}
    if filtercriteria is not None:
        import json

        if isinstance(filtercriteria, str):
            filtercriteria = json.loads(filtercriteria)
        payload["filtercriteria"] = filtercriteria
    if showsecurityanswers is not None:
        payload["showsecurityanswers"] = showsecurityanswers
    if extra:
        payload.update(extra)

    url = _url("/ECM/{path}/getUser")
    logger.info(f"get_user_details - URL: {url}")
    logger.info(f"get_user_details - Payload: {payload}")
    logger.info(f"get_user_details - Headers: {_headers(access_token)}")

    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(url, json=payload, headers=_headers(access_token))

    logger.info(f"get_user_details - Response Status: {resp.status_code}")
    logger.info(f"get_user_details - Response Body: {resp.text[:500]}")
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def get_list_of_users(
    q: Optional[Any] = None,
    fields: Optional[Any] = None,
    sort: Optional[Any] = None,
    order: Optional[Any] = None,
    offset: Optional[Any] = None,
    max: Optional[Any] = None,
    extra: Optional[dict] = None,
) -> dict:
    """
        This API returns the user information from SSM. This API will return only the user attributes which are not null or blank.

    You can search for a user based on any parameters given below and not only

        Folder: 2.0 Identity Administration/Users
        Method: GET /ECM/{path}/user
    """
    access_token = await get_token()
    payload: dict = {}
    if extra:
        payload.update(extra)
    query_params: dict = {}
    query_params["q"] = q or "accountExpired:0"
    query_params["fields"] = (
        fields
        or "username,firstname,lastname,email,accountExpired,statuskey,createddate,customeproperty11,customeproperty40"
    )
    query_params["sort"] = sort or "createddate"
    query_params["order"] = order or "desc"
    query_params["offset"] = offset or "0"
    query_params["max"] = max or "10"
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.get(
            _url("/ECM/{path}/user"),
            params=query_params,
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def addremove_user_from_sav_role(extra: Optional[dict] = None) -> dict:
    """
        This method grants/removes membership of a "user" to one or more roles in SSM.

    The `Authorization` must have `Bearer` followed by `Token`.

    Mandatory params:

    `username` - Username for the us

        Folder: 2.0 Identity Administration/Users
        Method: POST /ECM/{path}/addremoveuserfromrole
    """
    access_token = await get_token()
    payload: dict = {}
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/ECM/{path}/addremoveuserfromrole"),
            json=payload,
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def get_access_details_for_user(extra: Optional[dict] = None) -> dict:
    """
        This API call can be used to get the user details, account details, and details of all the entitlements the user has access to.

    This API will return only the entitlement attributes which are not n

        Folder: 2.0 Identity Administration/Users
        Method: POST /ECM/{path}/getAccessDetailsForUser
    """
    access_token = await get_token()
    payload: dict = {}
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/ECM/{path}/getAccessDetailsForUser"),
            json=payload,
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def get_flat_response_entitlement_details_for_user(
    username: Optional[Any] = None,
    entitlementtype: Optional[Any] = None,
    entitlement_value: Optional[Any] = None,
    endpoint: Optional[Any] = None,
    accountquery: Optional[Any] = None,
    userquery: Optional[Any] = None,
    offset: Optional[Any] = None,
    max: Optional[Any] = None,
    entquery: Optional[Any] = None,
    accentquery: Optional[Any] = None,
    extra: Optional[dict] = None,
) -> dict:
    """
        This API call can be used to get a flat response consisting of user details, account details, and details of all the entitlements the user has access to.

    This API will return only the entitlement

        Folder: 2.0 Identity Administration/Users
        Method: GET /ECM/{path}/v5/getEntDetailsforUsers
        Body fields: username, entitlementType, entitlement_value, endpoint, accountQuery, userQuery, offset, max, entQuery, accEntQuery
    """
    access_token = await get_token()
    payload: dict = {}
    if username is not None:
        payload["username"] = username
    if entitlementtype is not None:
        payload["entitlementType"] = entitlementtype
    if entitlement_value is not None:
        payload["entitlement_value"] = entitlement_value
    if endpoint is not None:
        payload["endpoint"] = endpoint
    if accountquery is not None:
        payload["accountQuery"] = accountquery
    if userquery is not None:
        payload["userQuery"] = userquery
    if offset is not None:
        payload["offset"] = offset
    if max is not None:
        payload["max"] = max
    if entquery is not None:
        payload["entQuery"] = entquery
    if accentquery is not None:
        payload["accEntQuery"] = accentquery
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.get(
            _url("/ECM/{path}/v5/getEntDetailsforUsers"), headers=_headers(access_token)
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def get_flat_response_role_details_for_user(
    username: Optional[Any] = None,
    userquery: Optional[Any] = None,
    rolequery: Optional[Any] = None,
    roleuseraccquery: Optional[Any] = None,
    rolename: Optional[Any] = None,
    max: Optional[Any] = None,
    offset: Optional[Any] = None,
    roletype: Optional[Any] = None,
    extra: Optional[dict] = None,
) -> dict:
    """
        This API call can be used to get a flat response consisting of user details and details of all the roles the user has access to.

    This API will return only the entitlement attributes which are not

        Folder: 2.0 Identity Administration/Users
        Method: GET /ECM/{path}/v5/getRoleDetailsforUsers
        Body fields: username, userQuery, roleQuery, roleUserAccQuery, rolename, max, offset, roletype
    """
    access_token = await get_token()
    payload: dict = {}
    if username is not None:
        payload["username"] = username
    if userquery is not None:
        payload["userQuery"] = userquery
    if rolequery is not None:
        payload["roleQuery"] = rolequery
    if roleuseraccquery is not None:
        payload["roleUserAccQuery"] = roleuseraccquery
    if rolename is not None:
        payload["rolename"] = rolename
    if max is not None:
        payload["max"] = max
    if offset is not None:
        payload["offset"] = offset
    if roletype is not None:
        payload["roletype"] = roletype
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.get(
            _url("/ECM/{path}/v5/getRoleDetailsforUsers"), headers=_headers(access_token)
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def authenticate_user(extra: Optional[dict] = None) -> dict:
    """
        This API call can be used to authenticate the user in SSM

    The `Authorization` must have `Bearer` followed by `Token`

    Mandatory Params:
    `username`,
    `password`

        Folder: 2.0 Identity Administration/Users
        Method: POST /ECM/{path}/authenticateUser
    """
    access_token = await get_token()
    payload: dict = {}
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/ECM/{path}/authenticateUser"),
            json=payload,
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def validate_user_data(
    username: Optional[Any] = None,
    firstname: Optional[Any] = None,
    lastname: Optional[Any] = None,
    ecp1: Optional[Any] = None,
    hcp1: Optional[Any] = None,
    extra: Optional[dict] = None,
) -> dict:
    """
        This API will validate the attribute values of an existing user.

    The `Authorization` must have `Bearer` followed by `Token`.

    Mandatory params:

    `username`

    Optional params:

    user properties like `cu

        Folder: 2.0 Identity Administration/Users
        Method: POST /ECM/{path}/validateUserData
        Body fields: username, firstname, lastname, ecp1, hcp1
    """
    access_token = await get_token()
    payload: dict = {}
    if username is not None:
        payload["username"] = username
    if firstname is not None:
        payload["firstname"] = firstname
    if lastname is not None:
        payload["lastname"] = lastname
    if ecp1 is not None:
        payload["ecp1"] = ecp1
    if hcp1 is not None:
        payload["hcp1"] = hcp1
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/ECM/{path}/validateUserData"),
            json=payload,
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def get_savroles(extra: Optional[dict] = None) -> dict:
    """
        StartFragment

    This API returns the SavRoles of an user in SSM.

    The `Authorization` must have `Bearer` followed by `Token`.

    Optional params:

    `max`,`offset`,`username`

    EndFragment

        Folder: 2.0 Identity Administration/Users
        Method: GET /ECM/{path}/getSavRoles
    """
    access_token = await get_token()
    payload: dict = {}
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.get(
            _url("/ECM/{path}/getSavRoles"), headers=_headers(access_token)
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def pii_image_upload(extra: Optional[dict] = None) -> dict:
    """
    PII Image Upload

    Folder: 2.0 Identity Administration/Users
    Method: POST /ECM{path}/idw/userImage/admin
    """
    access_token = await get_token()
    payload: dict = {}
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/ECM{path}/idw/userImage/admin"),
            json=payload,
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def pii_remove_image(extra: Optional[dict] = None) -> dict:
    """
        This API can remove images from both EIC and server directory.

    TYPE - DELETE
    BODY - n/a

    By default, users associated to ROLE_ADMIN or ROLE_ADMIN_SAVIYNTSUPPORT SAV roles can delete images from EIC

        Folder: 2.0 Identity Administration/Users
        Method: DELETE /ECM{path}/idw/userImage/removeImage/admin
    """
    access_token = await get_token()
    payload: dict = {}
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.delete(
            _url("/ECM{path}/idw/userImage/removeImage/admin"),
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def get_account_details(
    accountquery: Optional[Any] = None,
    advsearchcriteria: Optional[Any] = None,
    extra: Optional[dict] = None,
) -> dict:
    """
        This method returns a `List` of "Accounts" in SSM.

    The `Authorization` must have `Bearer` followed by `Token`.

    Optional params:
    `username`,
    `endpoint`,
    `max`,
    `offset`,
    `accountQuery`,
    `

        Folder: 2.0 Identity Administration/Accounts
        Method: POST /ECM/{path}/getAccounts
        Body fields: accountQuery, advsearchcriteria
    """
    access_token = await get_token()
    payload: dict = {}
    if accountquery is not None:
        payload["accountQuery"] = accountquery
    if advsearchcriteria is not None:
        payload["advsearchcriteria"] = advsearchcriteria
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/ECM/{path}/getAccounts"),
            json=payload,
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def export_account(extra: Optional[dict] = None) -> dict:
    """
        This API call can be used to fetch all the existing accounts in a particular endpoint and security system along with the account attributes.

    The `Authorization` must have `Bearer` followed by `Token`

        Folder: 2.0 Identity Administration/Accounts
        Method: POST /ECM/{path}/exportAccount
    """
    access_token = await get_token()
    payload: dict = {}
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/ECM/{path}/exportAccount"),
            json=payload,
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def create_account(
    securitysystem: Optional[Any] = None,
    endpoint: Optional[Any] = None,
    name: Optional[Any] = None,
    username: Optional[Any] = None,
    requestor: Optional[Any] = None,
    accountowner: Optional[Any] = None,
    description: Optional[Any] = None,
    displayname: Optional[Any] = None,
    comments: Optional[Any] = None,
    accountid: Optional[Any] = None,
    customproperty1: Optional[Any] = None,
    customproperty30: Optional[Any] = None,
    extra: Optional[dict] = None,
) -> dict:
    """
        This method creates a new "account" for an "endpoint" in SSM. All the input parameters it requires are attributes with which the new account record would get created.

    The `Authorization` header varia

        Folder: 2.0 Identity Administration/Accounts
        Method: POST /ECM/{path}/createAccount
        Body fields: securitysystem, endpoint, name, username, requestor, accountowner, description, displayname, comments, accountid, customproperty1, customproperty30, passwordchangestatus, privileged, usergroup
    """
    access_token = await get_token()
    payload: dict = {}
    if securitysystem is not None:
        payload["securitysystem"] = securitysystem
    if endpoint is not None:
        payload["endpoint"] = endpoint
    if name is not None:
        payload["name"] = name
    if username is not None:
        payload["username"] = username
    if requestor is not None:
        payload["requestor"] = requestor
    if accountowner is not None:
        payload["accountowner"] = accountowner
    if description is not None:
        payload["description"] = description
    if displayname is not None:
        payload["displayname"] = displayname
    if comments is not None:
        payload["comments"] = comments
    if accountid is not None:
        payload["accountid"] = accountid
    if customproperty1 is not None:
        payload["customproperty1"] = customproperty1
    if customproperty30 is not None:
        payload["customproperty30"] = customproperty30
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/ECM/{path}/createAccount"),
            json=payload,
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def update_account(
    securitysystem: Optional[Any] = None,
    endpoint: Optional[Any] = None,
    name: Optional[Any] = None,
    customproperty1: Optional[Any] = None,
    description: Optional[Any] = None,
    status: Optional[Any] = None,
    accountowner: Optional[Any] = None,
    extra: Optional[dict] = None,
) -> dict:
    """
        This method updates a particular "account" record in Saviynt, based on the account name.

    The `Authorization` must have `Bearer` followed by `Token`.

    Mandatory params:
    `securitysystem`,
    `endpoint

        Folder: 2.0 Identity Administration/Accounts
        Method: POST /ECM/{path}/updateAccount
        Body fields: securitysystem, endpoint, name, customproperty1, description, status, accountowner
    """
    access_token = await get_token()
    payload: dict = {}
    if securitysystem is not None:
        payload["securitysystem"] = securitysystem
    if endpoint is not None:
        payload["endpoint"] = endpoint
    if name is not None:
        payload["name"] = name
    if customproperty1 is not None:
        payload["customproperty1"] = customproperty1
    if description is not None:
        payload["description"] = description
    if status is not None:
        payload["status"] = status
    if accountowner is not None:
        payload["accountowner"] = accountowner
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/ECM/{path}/updateAccount"),
            json=payload,
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def assign_account_to_user(
    securitysystem: Optional[Any] = None,
    endpoint: Optional[Any] = None,
    accountname: Optional[Any] = None,
    username: Optional[Any] = None,
    extra: Optional[dict] = None,
) -> dict:
    """
    This method provisions an "Account" to a "User" in SSM.  The "Account" corresponds to a particular IT Application (e.g Microsoft Active Directory) which is modeled in SSM as "Endpoint" of a "Security

    Folder: 2.0 Identity Administration/Accounts
    Method: POST /ECM/{path}/assignAccountToUser
    Body fields: securitysystem, endpoint, accountname, username
    """
    access_token = await get_token()
    payload: dict = {}
    if securitysystem is not None:
        payload["securitysystem"] = securitysystem
    if endpoint is not None:
        payload["endpoint"] = endpoint
    if accountname is not None:
        payload["accountname"] = accountname
    if username is not None:
        payload["username"] = username
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/ECM/{path}/assignAccountToUser"),
            json=payload,
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def assign_entitlement_to_account(
    securitysystem: Optional[Any] = None,
    endpoint: Optional[Any] = None,
    accountname: Optional[Any] = None,
    entitlementtype: Optional[Any] = None,
    entitlementvalue: Optional[Any] = None,
    extra: Optional[dict] = None,
) -> dict:
    """
    This method provisions one or more "Entitlements" to an "Account". The "Entitlements" and "Account" correspond to a particular IT Application (e.g Microsoft Active Directory) which is modeled in SSM a

    Folder: 2.0 Identity Administration/Accounts
    Method: POST /ECM/{path}/assignAccountToEntitlement
    Body fields: securitysystem, endpoint, accountname, entitlementtype, entitlementvalue
    """
    access_token = await get_token()
    payload: dict = {}
    if securitysystem is not None:
        payload["securitysystem"] = securitysystem
    if endpoint is not None:
        payload["endpoint"] = endpoint
    if accountname is not None:
        payload["accountname"] = accountname
    if entitlementtype is not None:
        payload["entitlementtype"] = entitlementtype
    if entitlementvalue is not None:
        payload["entitlementvalue"] = entitlementvalue
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/ECM/{path}/assignAccountToEntitlement"),
            json=payload,
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def remove_entitlement_from_account(
    securitysystem: Optional[Any] = None,
    endpoint: Optional[Any] = None,
    accountname: Optional[Any] = None,
    entitlementtype: Optional[Any] = None,
    entitlementvalue: Optional[Any] = None,
    extra: Optional[dict] = None,
) -> dict:
    """
    This method deprovisions one or more "Entitlements" from an "Account". The "Entitlements" and "Account" correspond to a particular IT Application (e.g Microsoft Active Directory) which is modeled in S

    Folder: 2.0 Identity Administration/Accounts
    Method: POST /ECM/{path}/removeAccountToEntitlement
    Body fields: securitysystem, endpoint, accountname, entitlementtype, entitlementvalue
    """
    access_token = await get_token()
    payload: dict = {}
    if securitysystem is not None:
        payload["securitysystem"] = securitysystem
    if endpoint is not None:
        payload["endpoint"] = endpoint
    if accountname is not None:
        payload["accountname"] = accountname
    if entitlementtype is not None:
        payload["entitlementtype"] = entitlementtype
    if entitlementvalue is not None:
        payload["entitlementvalue"] = entitlementvalue
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/ECM/{path}/removeAccountToEntitlement"),
            json=payload,
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def create_privilege(
    securitysystem: Optional[Any] = None,
    endpoint: Optional[Any] = None,
    entitlementtype: Optional[Any] = None,
    privilege: Optional[Any] = None,
    extra: Optional[dict] = None,
) -> dict:
    """
        This API updates an endpoint in EIC.

    The Authorization must have a Bearer followed by a Token.
    Mandatory parameters:
    • Endpoint
    • Securitysystem
    • Entitlementtype
    • attributename

    Optional

        Folder: 2.0 Identity Administration/Entitlements/Privileges
        Method: PUT /ECM/{path}/createPrivilege
        Body fields: securitysystem, endpoint, entitlementtype, privilege
    """
    access_token = await get_token()
    payload: dict = {}
    if securitysystem is not None:
        payload["securitysystem"] = securitysystem
    if endpoint is not None:
        payload["endpoint"] = endpoint
    if entitlementtype is not None:
        payload["entitlementtype"] = entitlementtype
    if privilege is not None:
        payload["privilege"] = privilege
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.put(
            _url("/ECM/{path}/createPrivilege"),
            json=payload,
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def update_privilege(extra: Optional[dict] = None) -> dict:
    """
        This API updates an endpoint in EIC.
    The Authorization must have a Bearer followed by a Token.
    Mandatory parameters:
    • Endpoint
    • Securitysystem
    • Entitlementtype
    • attributename

    Optional

        Folder: 2.0 Identity Administration/Entitlements/Privileges
        Method: PUT /ECM/{path}/updatePrivilege
    """
    access_token = await get_token()
    payload: dict = {}
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.put(
            _url("/ECM/{path}/updatePrivilege"),
            json=payload,
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def delete_privilege(
    securitysystem: Optional[Any] = None,
    endpoint: Optional[Any] = None,
    entitlementtype: Optional[Any] = None,
    privilege: Optional[Any] = None,
    extra: Optional[dict] = None,
) -> dict:
    """
        {{url}}/ECM/{{path}}/deletePrivilege
    This API updates an endpoint in EIC.

    The Authorization must have a Bearer followed by a Token.

        Folder: 2.0 Identity Administration/Entitlements/Privileges
        Method: PUT /ECM/api/v5/deletePrivilege
        Body fields: securitysystem, endpoint, entitlementtype, privilege
    """
    access_token = await get_token()
    payload: dict = {}
    if securitysystem is not None:
        payload["securitysystem"] = securitysystem
    if endpoint is not None:
        payload["endpoint"] = endpoint
    if entitlementtype is not None:
        payload["entitlementtype"] = entitlementtype
    if privilege is not None:
        payload["privilege"] = privilege
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.put(
            _url("/ECM/api/v5/deletePrivilege"),
            json=payload,
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def get_entitlements(
    username: Optional[Any] = None,
    endpoint: Optional[Any] = None,
    entquery: Optional[Any] = None,
    entownerwithrank: Optional[Any] = None,
    returnentitlementmap: Optional[Any] = None,
    extra: Optional[dict] = None,
) -> dict:
    """
        This API can be used to get the list of all the entitlements.

    This API call can be used to get the list and details of all the entitlements the user has access to.

    This API will return only the

        Folder: 2.0 Identity Administration/Entitlements
        Method: POST /ECM/{path}/getEntitlements
        Body fields: username, endpoint, entQuery, entownerwithrank, returnentitlementmap
    """
    access_token = await get_token()
    payload: dict = {}
    if username is not None:
        payload["username"] = username
    if endpoint is not None:
        payload["endpoint"] = endpoint
    if entquery is not None:
        payload["entQuery"] = entquery
    if entownerwithrank is not None:
        payload["entownerwithrank"] = entownerwithrank
    if returnentitlementmap is not None:
        payload["returnentitlementmap"] = returnentitlementmap
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/ECM/{path}/getEntitlements"),
            json=payload,
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def get_entitlements_copy(
    username: Optional[Any] = None,
    endpoint: Optional[Any] = None,
    entquery: Optional[Any] = None,
    entownerwithrank: Optional[Any] = None,
    returnentitlementmap: Optional[Any] = None,
    extra: Optional[dict] = None,
) -> dict:
    """
        This API can be used to get the list of all the entitlements.

    This API call can be used to get the list and details of all the entitlements the user has access to.

    This API will return only the

        Folder: 2.0 Identity Administration/Entitlements
        Method: POST /ECM/{path}/getEntitlements
        Body fields: username, endpoint, entQuery, entownerwithrank, returnentitlementmap
    """
    access_token = await get_token()
    payload: dict = {}
    if username is not None:
        payload["username"] = username
    if endpoint is not None:
        payload["endpoint"] = endpoint
    if entquery is not None:
        payload["entQuery"] = entquery
    if entownerwithrank is not None:
        payload["entownerwithrank"] = entownerwithrank
    if returnentitlementmap is not None:
        payload["returnentitlementmap"] = returnentitlementmap
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/ECM/{path}/getEntitlements"),
            json=payload,
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def get_child_entitlements(
    endpointkey: Optional[Any] = None,
    endpointname: Optional[Any] = None,
    entitlementtypekey: Optional[Any] = None,
    entitlementtypename: Optional[Any] = None,
    parententitlementvalue: Optional[Any] = None,
    parententitlementvaluekey: Optional[Any] = None,
    entquery: Optional[Any] = None,
    childentquery: Optional[Any] = None,
    entitlements2query: Optional[Any] = None,
    responsefields: Optional[Any] = None,
    max: Optional[Any] = None,
    offset: Optional[Any] = None,
    extra: Optional[dict] = None,
) -> dict:
    """
        This API can be used to get the list of all child entitlements.

    The `Authorization` must have `Bearer` followed by `Token`.

    Mandatory params:

    `endpointname`/`endpointkey` - if both are passed endpo

        Folder: 2.0 Identity Administration/Entitlements
        Method: GET /ECM/{path}/getChildEntitlements
        Body fields: endpointkey, endpointname, entitlementtypekey, entitlementtypename, parententitlementvalue, parententitlementvaluekey, entquery, childentquery, entitlements2query, responsefields, max, offset
    """
    access_token = await get_token()
    payload: dict = {}
    if endpointkey is not None:
        payload["endpointkey"] = endpointkey
    if endpointname is not None:
        payload["endpointname"] = endpointname
    if entitlementtypekey is not None:
        payload["entitlementtypekey"] = entitlementtypekey
    if entitlementtypename is not None:
        payload["entitlementtypename"] = entitlementtypename
    if parententitlementvalue is not None:
        payload["parententitlementvalue"] = parententitlementvalue
    if parententitlementvaluekey is not None:
        payload["parententitlementvaluekey"] = parententitlementvaluekey
    if entquery is not None:
        payload["entquery"] = entquery
    if childentquery is not None:
        payload["childentquery"] = childentquery
    if entitlements2query is not None:
        payload["entitlements2query"] = entitlements2query
    if responsefields is not None:
        payload["responsefields"] = responsefields
    if max is not None:
        payload["max"] = max
    if offset is not None:
        payload["offset"] = offset
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.get(
            _url("/ECM/{path}/getChildEntitlements"), headers=_headers(access_token)
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def createupdate_entitlement(
    endpoint: Optional[Any] = None,
    entitlementtype: Optional[Any] = None,
    entitlement_value: Optional[Any] = None,
    status: Optional[Any] = None,
    updatedentitlement_value: Optional[
        Any
    ] = "Accounts Receivable Specialist (Unconstrained) Test",
    extra: Optional[dict] = None,
) -> dict:
    """
        This method creates a new "entitlementvalue" for an "endpoint" in SSM. All the input parameters it requires are attributes with which the new account record would get created.

    Ensure: The `Authoriz

        Folder: 2.0 Identity Administration/Entitlements
        Method: POST /ECM/{path}/createUpdateEntitlement
        Body fields: endpoint, entitlementtype, entitlement_value, status, updatedentitlement_value
    """
    access_token = await get_token()
    payload: dict = {}
    if endpoint is not None:
        payload["endpoint"] = endpoint
    if entitlementtype is not None:
        payload["entitlementtype"] = entitlementtype
    if entitlement_value is not None:
        payload["entitlement_value"] = entitlement_value
    if status is not None:
        payload["status"] = status
    if updatedentitlement_value is not None:
        payload["updatedentitlement_value"] = updatedentitlement_value
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/ECM/{path}/createUpdateEntitlement"),
            json=payload,
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def get_entitlement_values_for_endpoint(
    endpoint: Optional[Any] = None,
    entitlementtype: Optional[Any] = None,
    entownerwithrank: Optional[Any] = None,
    extra: Optional[dict] = None,
) -> dict:
    """
        This method returns a `List` of "EntitlementValues" for a specific endpoint in SSM.

    The `Authorization` must have `Bearer` followed by `Token`.

    Mandatory params:
    `endpoint`

    Optional params:

        Folder: 2.0 Identity Administration/Entitlements
        Method: POST /ECM/api/getEntitlementValuesForEndpoint
        Body fields: endpoint, entitlementType, entownerwithrank
    """
    access_token = await get_token()
    payload: dict = {}
    if endpoint is not None:
        payload["endpoint"] = endpoint
    if entitlementtype is not None:
        payload["entitlementType"] = entitlementtype
    if entownerwithrank is not None:
        payload["entownerwithrank"] = entownerwithrank
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/ECM/api/getEntitlementValuesForEndpoint"),
            json=payload,
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def get_list_of_privileges_for_entitlement_type(
    extra: Optional[dict] = None,
) -> dict:
    """
        This API gives the list of privileges for an entitlement type.

    The `Authorization` must have `Bearer` followed by `Token`.

    Mandatory params:
    `endpoint`

    Optional params:
    `max`, `offset`, `e

        Folder: 2.0 Identity Administration/Entitlements
        Method: POST /ECM/{path}/getListofPrivileges
    """
    access_token = await get_token()
    payload: dict = {}
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/ECM/{path}/getListofPrivileges"),
            json=payload,
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def remove_entitlement_from_role(
    requestor: Optional[Any] = None,
    rolename: Optional[Any] = None,
    rolekey: Optional[Any] = None,
    comments: Optional[Any] = None,
    entitlements: Optional[Any] = None,
    extra: Optional[dict] = None,
) -> dict:
    """
        This API removes entitlement from role.

    The `Authorization` must have `Bearer` followed by `Token`.

    Mandatory params:

    `rolename` or `rolekey` (if both are passed then rolekey will be considered), `

        Folder: 2.0 Identity Administration/Entitlements
        Method: POST /ECM/{path}/removeEntitlementsFromRole
        Body fields: requestor, rolename, rolekey, comments, entitlements
    """
    access_token = await get_token()
    payload: dict = {}
    if requestor is not None:
        payload["requestor"] = requestor
    if rolename is not None:
        payload["rolename"] = rolename
    if rolekey is not None:
        payload["rolekey"] = rolekey
    if comments is not None:
        payload["comments"] = comments
    if entitlements is not None:
        payload["entitlements"] = entitlements
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/ECM/{path}/removeEntitlementsFromRole"),
            json=payload,
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def add_role(
    username: Optional[Any] = None,
    rolename: Optional[Any] = None,
    extra: Optional[dict] = None,
) -> dict:
    """
        This API adds role to user.

    The `Authorization` must have `Bearer` followed by `Token`.

    Mandatory params:

    `username`,
    `rolename`

        Folder: 2.0 Identity Administration/Roles
        Method: POST /ECM/{path}/addrole
        Body fields: username, rolename
    """
    access_token = await get_token()
    payload: dict = {}
    if username is not None:
        payload["username"] = username
    if rolename is not None:
        payload["rolename"] = rolename
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/ECM/{path}/addrole"), json=payload, headers=_headers(access_token)
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def get_role_details_for_user(extra: Optional[dict] = None) -> dict:
    """
        This API can be used to get the list of all the roles.

    This API call can be used to get the list and details of all the roles associated to the user.

    The `Authorization` must have `Bearer` followed

        Folder: 2.0 Identity Administration/Roles
        Method: POST /ECM/{path}/getRoles
    """
    access_token = await get_token()
    payload: dict = {}
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/ECM/{path}/getRoles"), json=payload, headers=_headers(access_token)
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def get_role_details(extra: Optional[dict] = None) -> dict:
    """
        This API can be used to get the list of all the roles.

    This API call can be used to get the list and details of all the roles associated to the user.

    The `Authorization` must have `Bearer` followed

        Folder: 2.0 Identity Administration/Roles
        Method: POST /ECM/{path}/getRoles
    """
    access_token = await get_token()
    payload: dict = {}
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/ECM/{path}/getRoles"), json=payload, headers=_headers(access_token)
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def get_firefighter_role_details(extra: Optional[dict] = None) -> dict:
    """
        This method returns a `List` of active "FireFighter" roles in SSM.

    The `Authorization` must have `Bearer` followed by `Token`.

    No params

        Folder: 2.0 Identity Administration/Roles
        Method: POST /ECM/{path}/getFireFighterRoles
    """
    access_token = await get_token()
    payload: dict = {}
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/ECM/{path}/getFireFighterRoles"),
            json=payload,
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def remove_role(
    username: Optional[Any] = None,
    rolename: Optional[Any] = None,
    extra: Optional[dict] = None,
) -> dict:
    """
        This API removes role from user.

    The `Authorization` must have `Bearer` followed by `Token`.

    Mandatory params:

    `username`,
    `rolename`

        Folder: 2.0 Identity Administration/Roles
        Method: POST /ECM/{path}/removerole
        Body fields: username, rolename
    """
    access_token = await get_token()
    payload: dict = {}
    if username is not None:
        payload["username"] = username
    if rolename is not None:
        payload["rolename"] = rolename
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/ECM/{path}/removerole"), json=payload, headers=_headers(access_token)
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def create_endpoint(
    endpointname: Optional[Any] = None,
    displayname: Optional[Any] = None,
    securitysystem: Optional[Any] = None,
    description: Optional[Any] = None,
    ownertype: Optional[Any] = None,
    owner: Optional[Any] = None,
    resourceownertype: Optional[Any] = None,
    accessquery: Optional[Any] = None,
    enablecopyaccess: Optional[Any] = None,
    disablenewaccountrequestifaccountexists: Optional[Any] = None,
    disableremoveaccount: Optional[Any] = None,
    disablemodifyaccount: Optional[Any] = None,
    extra: Optional[dict] = None,
) -> dict:
    """
        This API creates an endpoint in EIC.

    The `Authorization` must have a `Bearer` followed by a `Token`.

    Mandatory parameters:

    - `endpointname`: Enter the name of the endpoint. Provide a logical name f

        Folder: 2.0 Identity Administration/Endpoints
        Method: POST /{path}/createEndpoint
        Body fields: endpointname, displayName, securitysystem, description, ownerType, owner, resourceOwnerType, accessquery, enableCopyAccess, disableNewAccountRequestIfAccountExists, disableRemoveAccount, disableModifyAccount, userAccountCorrelationRule, connectionconfig
    """
    access_token = await get_token()
    payload: dict = {}
    if endpointname is not None:
        payload["endpointname"] = endpointname
    if displayname is not None:
        payload["displayName"] = displayname
    if securitysystem is not None:
        payload["securitysystem"] = securitysystem
    if description is not None:
        payload["description"] = description
    if ownertype is not None:
        payload["ownerType"] = ownertype
    if owner is not None:
        payload["owner"] = owner
    if resourceownertype is not None:
        payload["resourceOwnerType"] = resourceownertype
    if accessquery is not None:
        payload["accessquery"] = accessquery
    if enablecopyaccess is not None:
        payload["enableCopyAccess"] = enablecopyaccess
    if disablenewaccountrequestifaccountexists is not None:
        payload["disableNewAccountRequestIfAccountExists"] = (
            disablenewaccountrequestifaccountexists
        )
    if disableremoveaccount is not None:
        payload["disableRemoveAccount"] = disableremoveaccount
    if disablemodifyaccount is not None:
        payload["disableModifyAccount"] = disablemodifyaccount
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/{path}/createEndpoint"), json=payload, headers=_headers(access_token)
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def update_endpoint(extra: Optional[dict] = None) -> dict:
    """
        This API updates an endpoint within the Saviynt EIC.

    The `Authorization` must have a `Bearer` followed by a `Token`.

    Note: From Release v23.9, a new parameter **`requestableRoleType`** is introduced

        Folder: 2.0 Identity Administration/Endpoints
        Method: PUT {{path}}/updateEndpoint
    """
    access_token = await get_token()
    payload: dict = {}
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.put(
            _url("{{path}}/updateEndpoint"),
            json=payload,
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def get_list_of_endpoints(
    filtercriteria: Optional[Any] = None,
    extra: Optional[dict] = None,
) -> dict:
    """
        This API returns list of Endpoints in EIC.

    The `Authorization` must have `Bearer` followed by `Token`.

    Optional params:
    `connectionType`,
    `endpointkey`,
    `endpointname`,
    `max`,
    `offset`,


        Folder: 2.0 Identity Administration/Endpoints
        Method: POST /ECM/{path}/getEndpoints
        Body fields: filterCriteria
    """
    access_token = await get_token()
    payload: dict = {}
    if filtercriteria is not None:
        payload["filterCriteria"] = filtercriteria
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/ECM/{path}/getEndpoints"),
            json=payload,
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def create_entitlement_type(
    entitlementname: Optional[Any] = None,
    endpointname: Optional[Any] = None,
    entitlementdescription: Optional[Any] = None,
    workflow: Optional[Any] = None,
    customproperty1: Optional[Any] = None,
    extra: Optional[dict] = None,
) -> dict:
    """
        This API creates Entitlement Type in SSM.

    The `Authorization` must have `Bearer` followed by `Token`.

    Mandatory params:

    `entitlementname`,
    `endpointname`

    Optional params:

    `entitlementdescription`

        Folder: 2.0 Identity Administration/Endpoints
        Method: POST /ECM/{path}/createEntitlementType
        Body fields: entitlementname, endpointname, entitlementdescription, workflow, customproperty1
    """
    access_token = await get_token()
    payload: dict = {}
    if entitlementname is not None:
        payload["entitlementname"] = entitlementname
    if endpointname is not None:
        payload["endpointname"] = endpointname
    if entitlementdescription is not None:
        payload["entitlementdescription"] = entitlementdescription
    if workflow is not None:
        payload["workflow"] = workflow
    if customproperty1 is not None:
        payload["customproperty1"] = customproperty1
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/ECM/{path}/createEntitlementType"),
            json=payload,
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def update_entitlement_type(
    entitlementname: Optional[Any] = None,
    endpointname: Optional[Any] = None,
    entitlementdescription: Optional[Any] = None,
    workflow: Optional[Any] = None,
    customproperty1: Optional[Any] = None,
    customproperty9: Optional[Any] = None,
    availablequeryserviceaccount: Optional[Any] = None,
    selectedqueryserviceaccount: Optional[Any] = None,
    arsrequestableentitlementquery: Optional[
        Any
    ] = "ev.status=1 and ev.customproperty1='TRUE'",
    arsselectedentitlementquery: Optional[Any] = None,
    createtaskaction: Optional[Any] = None,
    requestdatesconfjson: Optional[Any] = None,
    extra: Optional[dict] = None,
) -> dict:
    """
        This API updates Entitlement Type in SSM.

    The `Authorization` must have `Bearer` followed by `Token`.

    Mandatory params:
            `entitlementname`,
            `endpointname`,

    Optional params:
            `entitlement

        Folder: 2.0 Identity Administration/Endpoints
        Method: PUT /ECM/{path}/updateEntitlementType
        Body fields: entitlementname, endpointname, entitlementdescription, workflow, customproperty1, customproperty9, availableQueryServiceAccount, selectedQueryServiceAccount, arsRequestableEntitlementQuery, arsSelectedEntitlementQuery, createTaskAction, requestDatesConfJson, startDateInRevokeRequest, startEndDateInRequest, allowRemoveAllEntitlementInRequest
    """
    access_token = await get_token()
    payload: dict = {}
    if entitlementname is not None:
        payload["entitlementname"] = entitlementname
    if endpointname is not None:
        payload["endpointname"] = endpointname
    if entitlementdescription is not None:
        payload["entitlementdescription"] = entitlementdescription
    if workflow is not None:
        payload["workflow"] = workflow
    if customproperty1 is not None:
        payload["customproperty1"] = customproperty1
    if customproperty9 is not None:
        payload["customproperty9"] = customproperty9
    if availablequeryserviceaccount is not None:
        payload["availableQueryServiceAccount"] = availablequeryserviceaccount
    if selectedqueryserviceaccount is not None:
        payload["selectedQueryServiceAccount"] = selectedqueryserviceaccount
    if arsrequestableentitlementquery is not None:
        payload["arsRequestableEntitlementQuery"] = arsrequestableentitlementquery
    if arsselectedentitlementquery is not None:
        payload["arsSelectedEntitlementQuery"] = arsselectedentitlementquery
    if createtaskaction is not None:
        payload["createTaskAction"] = createtaskaction
    if requestdatesconfjson is not None:
        payload["requestDatesConfJson"] = requestdatesconfjson
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.put(
            _url("/ECM/{path}/updateEntitlementType"),
            json=payload,
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def get_list_of_entitlement_types(
    entitlementname: Optional[Any] = None,
    max: Optional[Any] = None,
    offset: Optional[Any] = None,
    endpointname: Optional[Any] = None,
    extra: Optional[dict] = None,
) -> dict:
    """
        This API returns list of Entitlement Types in SSM.

    The `Authorization` must have `Bearer` followed by `Token`.

    Optional params:

    `entitlementname`,
    `max`,
    `offset`,
    `endpointname`

        Folder: 2.0 Identity Administration/Endpoints
        Method: GET /ECM/{path}/getEntitlementTypes
    """
    access_token = await get_token()
    payload: dict = {}
    if extra:
        payload.update(extra)
    query_params: dict = {}
    if entitlementname is not None:
        query_params["entitlementname"] = entitlementname
    if max is not None:
        query_params["max"] = max
    if offset is not None:
        query_params["offset"] = offset
    if endpointname is not None:
        query_params["endpointname"] = endpointname
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.get(
            _url("/ECM/{path}/getEntitlementTypes"),
            params=query_params,
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def create_dynamic_attribute(
    securitysystem: Optional[Any] = None,
    endpoint: Optional[Any] = None,
    username: Optional[Any] = None,
    dynamicattributes: Optional[Any] = None,
    extra: Optional[dict] = None,
) -> dict:
    """
        This API creates dynamic attributes in EIC.

    The `Authorization` must have `Bearer` followed by `Token`.

    Mandatory params:

    `securitysystem`

    `endpoint`

    `updateuser`

    `dynamicattributes` - `attribut

        Folder: 2.0 Identity Administration/Endpoints
        Method: POST /{path}/createDynamicAttribute
        Body fields: securitysystem, endpoint, username, dynamicattributes
    """
    access_token = await get_token()
    payload: dict = {}
    if securitysystem is not None:
        payload["securitysystem"] = securitysystem
    if endpoint is not None:
        payload["endpoint"] = endpoint
    if username is not None:
        payload["username"] = username
    if dynamicattributes is not None:
        payload["dynamicattributes"] = dynamicattributes
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/{path}/createDynamicAttribute"),
            json=payload,
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def update_dynamic_attribute(
    securitysystem: Optional[Any] = None,
    endpoint: Optional[Any] = None,
    updateuser: Optional[Any] = None,
    dynamicattributes: Optional[Any] = None,
    extra: Optional[dict] = None,
) -> dict:
    """
        This API updates dynamic attributes in SSM.

    The `Authorization` must have `Bearer` followed by `Token`.

    Mandatory params:

    `securitysystem`

    `endpoint`

    `updateuser`

    `dynamicattributes` - `attribut

        Folder: 2.0 Identity Administration/Endpoints
        Method: PUT /ECM/{path}/updateDynamicAttribute
        Body fields: securitysystem, endpoint, updateuser, dynamicattributes
    """
    access_token = await get_token()
    payload: dict = {}
    if securitysystem is not None:
        payload["securitysystem"] = securitysystem
    if endpoint is not None:
        payload["endpoint"] = endpoint
    if updateuser is not None:
        payload["updateuser"] = updateuser
    if dynamicattributes is not None:
        payload["dynamicattributes"] = dynamicattributes
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.put(
            _url("/ECM/{path}/updateDynamicAttribute"),
            json=payload,
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def fetch_dynamic_attributes(
    securitysystem: Optional[Any] = None,
    endpoint: Optional[Any] = None,
    dynamicattributes: Optional[Any] = None,
    offset: Optional[Any] = None,
    max: Optional[Any] = None,
    requesttype: Optional[Any] = None,
    extra: Optional[dict] = None,
) -> dict:
    """
        This API fetches the dynamic attributes in SSM.

    The `Authorization` must have `Bearer` followed by `Token`.

    Optional params:

    `securitysystem`

    `endpoint`

    `dynamicattributes`

    `max`, `offset`,

    `re

        Folder: 2.0 Identity Administration/Endpoints
        Method: GET /ECM/{path}/fetchDynamicAttribute
        Body fields: securitysystem, endpoint, dynamicattributes, offset, max, requesttype
    """
    access_token = await get_token()
    payload: dict = {}
    if securitysystem is not None:
        payload["securitysystem"] = securitysystem
    if endpoint is not None:
        payload["endpoint"] = endpoint
    if dynamicattributes is not None:
        payload["dynamicattributes"] = dynamicattributes
    if offset is not None:
        payload["offset"] = offset
    if max is not None:
        payload["max"] = max
    if requesttype is not None:
        payload["requesttype"] = requesttype
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.get(
            _url("/ECM/{path}/fetchDynamicAttribute"), headers=_headers(access_token)
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def delete_dynamic_attribute(
    securitysystem: Optional[Any] = None,
    endpoint: Optional[Any] = None,
    updateuser: Optional[Any] = None,
    dynamicattributes: Optional[Any] = None,
    extra: Optional[dict] = None,
) -> dict:
    """
        This API deletes dynamic attributes in SSM.

    The `Authorization` must have `Bearer` followed by `Token`.

    Mandatory params:

    `securitysystem`

    `endpoint`

    `updateuser`

    `dynamicattributes` - attribute

        Folder: 2.0 Identity Administration/Endpoints
        Method: DELETE /ECM/{path}/deleteDynamicAttribute
        Body fields: securitysystem, endpoint, updateuser, dynamicattributes
    """
    access_token = await get_token()
    payload: dict = {}
    if securitysystem is not None:
        payload["securitysystem"] = securitysystem
    if endpoint is not None:
        payload["endpoint"] = endpoint
    if updateuser is not None:
        payload["updateuser"] = updateuser
    if dynamicattributes is not None:
        payload["dynamicattributes"] = dynamicattributes
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.delete(
            _url("/ECM/{path}/deleteDynamicAttribute"), headers=_headers(access_token)
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def create_security_system(extra: Optional[dict] = None) -> dict:
    """
        This API creates Security System in EIC.

    The `Authorization` must have `Bearer` followed by `Token`.

    Mandatory params:

    `systemname`
    `displayName`

    Optional params:

    `hostname`
    `port`
    `accessA

        Folder: 2.0 Identity Administration/Security Systems
        Method: POST /ECM/{path}/createSecuritySystem
    """
    access_token = await get_token()
    payload: dict = {}
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/ECM/{path}/createSecuritySystem"),
            json=payload,
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def update_security_system(
    systemname: Optional[Any] = None,
    displayname: Optional[Any] = None,
    hostname: Optional[Any] = None,
    port: Optional[Any] = None,
    accessaddworkflow: Optional[Any] = None,
    accessremoveworkflow: Optional[Any] = None,
    addserviceaccountworkflow: Optional[Any] = None,
    removeserviceaccountworkflow: Optional[Any] = None,
    connectionparameters: Optional[Any] = '{"conn params":"test1"}',
    automatedprovisioning: Optional[Any] = None,
    connectionname: Optional[Any] = None,
    provisioningconnection: Optional[Any] = None,
    extra: Optional[dict] = None,
) -> dict:
    """
        This API updates Security system in SSM.

    The `Authorization` must have `Bearer` followed by `Token`.

    Mandatory params:

    `systemname`

    Optional params:

    `displayName`,
    `hostname`,
    `port`,
    `acce

        Folder: 2.0 Identity Administration/Security Systems
        Method: PUT /ECM/{path}/updateSecuritySystem
        Body fields: systemname, displayName, hostname, port, accessAddWorkflow, accessRemoveWorkflow, addServiceAccountWorkflow, removeServiceAccountWorkflow, connectionparameters, automatedProvisioning, connectionname, provisioningConnection, serviceDeskConnection, provisioningcomments, action
    """
    access_token = await get_token()
    payload: dict = {}
    if systemname is not None:
        payload["systemname"] = systemname
    if displayname is not None:
        payload["displayName"] = displayname
    if hostname is not None:
        payload["hostname"] = hostname
    if port is not None:
        payload["port"] = port
    if accessaddworkflow is not None:
        payload["accessAddWorkflow"] = accessaddworkflow
    if accessremoveworkflow is not None:
        payload["accessRemoveWorkflow"] = accessremoveworkflow
    if addserviceaccountworkflow is not None:
        payload["addServiceAccountWorkflow"] = addserviceaccountworkflow
    if removeserviceaccountworkflow is not None:
        payload["removeServiceAccountWorkflow"] = removeserviceaccountworkflow
    if connectionparameters is not None:
        payload["connectionparameters"] = connectionparameters
    if automatedprovisioning is not None:
        payload["automatedProvisioning"] = automatedprovisioning
    if connectionname is not None:
        payload["connectionname"] = connectionname
    if provisioningconnection is not None:
        payload["provisioningConnection"] = provisioningconnection
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.put(
            _url("/ECM/{path}/updateSecuritySystem"),
            json=payload,
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def get_list_of_security_systems(
    systemname: Optional[Any] = None,
    max: Optional[Any] = None,
    offset: Optional[Any] = None,
    connectionname: Optional[Any] = None,
    connectiontype: Optional[Any] = None,
    extra: Optional[dict] = None,
) -> dict:
    """
        This API returns list of Security Systems in SSM.

    The `Authorization` must have `Bearer` followed by `Token`.

    Optional params:

    `systemname`,
    `max`,`offset`,
    `connectionname`,
    `connectionType`

        Folder: 2.0 Identity Administration/Security Systems
        Method: GET /ECM/{path}/v5/getSecuritySystems
    """
    access_token = await get_token()
    payload: dict = {}
    if extra:
        payload.update(extra)
    query_params: dict = {}
    if systemname is not None:
        query_params["systemname"] = systemname
    if max is not None:
        query_params["max"] = max
    if offset is not None:
        query_params["offset"] = offset
    if connectionname is not None:
        query_params["connectionname"] = connectionname
    if connectiontype is not None:
        query_params["connectionType"] = connectiontype
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.get(
            _url("/ECM/{path}/v5/getSecuritySystems"),
            params=query_params,
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def createupdate_usergroup(
    usergroup: Optional[Any] = None,
    user_groupdescription: Optional[Any] = None,
    username: Optional[Any] = None,
    users: Optional[Any] = None,
    entitlements: Optional[Any] = None,
    owners: Optional[Any] = None,
    extra: Optional[dict] = None,
) -> dict:
    """
        This API create or update usergroup in SSM.

    The `Authorization` must have `Bearer` followed by `Token`.

    Mandatory params:

    `usergroup`,
    `username`

    Optional params:

    `user_groupdescription`,

    `users

        Folder: 2.0 Identity Administration/User Groups
        Method: POST /ECM/{path}/createUpdateUserGroup
        Body fields: usergroup, user_groupdescription, username, users, entitlements, owners
    """
    access_token = await get_token()
    payload: dict = {}
    if usergroup is not None:
        payload["usergroup"] = usergroup
    if user_groupdescription is not None:
        payload["user_groupdescription"] = user_groupdescription
    if username is not None:
        payload["username"] = username
    if users is not None:
        payload["users"] = users
    if entitlements is not None:
        payload["entitlements"] = entitlements
    if owners is not None:
        payload["owners"] = owners
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/ECM/{path}/createUpdateUserGroup"),
            json=payload,
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def addremove_user_from_usergroup(extra: Optional[dict] = None) -> dict:
    """
        This API is used to add or remove user from a usergroup in SSM

    The `Authorization` must have `Bearer` followed by `Token`.

    Mandatory params:

    `username` - User which needs to be added/ remove

        Folder: 2.0 Identity Administration/User Groups
        Method: POST /ECM/{path}/addRemoveUserFromUserGroup
    """
    access_token = await get_token()
    payload: dict = {}
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/ECM/{path}/addRemoveUserFromUserGroup"),
            json=payload,
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def delete_usergroup(
    username: Optional[Any] = None,
    usergroup: Optional[Any] = None,
    extra: Optional[dict] = None,
) -> dict:
    """
        This API delete usergroup in SSM.

    The `Authorization` must have `Bearer` followed by `Token`.

    Mandatory params:

    `username`,
    `usergroup`

        Folder: 2.0 Identity Administration/User Groups
        Method: POST /ECM/{path}/deleteUserGroup
        Body fields: username, usergroup
    """
    access_token = await get_token()
    payload: dict = {}
    if username is not None:
        payload["username"] = username
    if usergroup is not None:
        payload["usergroup"] = usergroup
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/ECM/{path}/deleteUserGroup"),
            json=payload,
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def get_list_of_usergroups(
    usergroupname: Optional[Any] = None,
    usergroupkey: Optional[Any] = None,
    systemname: Optional[Any] = None,
    offset: Optional[Any] = None,
    connectionname: Optional[Any] = None,
    connectiontype: Optional[Any] = None,
    extra: Optional[dict] = None,
) -> dict:
    """
        This API returns list of UserGroups in SSM.

    The `Authorization` must have `Bearer` followed by `Token`.

    Optional params:

    `usergroupkey`,
    `usergroupname`,
    `usergroupdescription`,`groupid`,
    `max (def

        Folder: 2.0 Identity Administration/User Groups
        Method: POST /ECM/{path}/fetchUserGroup
        Body fields: usergroupname, usergroupkey
    """
    access_token = await get_token()
    payload: dict = {}
    if usergroupname is not None:
        payload["usergroupname"] = usergroupname
    if usergroupkey is not None:
        payload["usergroupkey"] = usergroupkey
    if extra:
        payload.update(extra)
    query_params: dict = {}
    if systemname is not None:
        query_params["systemname"] = systemname
    if offset is not None:
        query_params["offset"] = offset
    if connectionname is not None:
        query_params["connectionname"] = connectionname
    if connectiontype is not None:
        query_params["connectionType"] = connectiontype
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/ECM/{path}/fetchUserGroup"),
            json=payload,
            params=query_params,
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def create_organization(
    organizationname: Optional[Any] = None,
    username: Optional[Any] = None,
    primarycontact: Optional[Any] = None,
    comments: Optional[Any] = None,
    status: Optional[Any] = None,
    customproperty5: Optional[Any] = None,
    customproperty10: Optional[Any] = None,
    organizationtype: Optional[Any] = None,
    parentorganization: Optional[Any] = None,
    location: Optional[Any] = None,
    endpoints: Optional[Any] = None,
    roles: Optional[Any] = None,
    extra: Optional[dict] = None,
) -> dict:
    """
        This API creates an organization in SSM.

    The `Authorization` must have `Bearer` followed by `Token`.

    Mandatory params:

    `organizationname`,
    `username` - user who is creating the organization

    Option

        Folder: 2.0 Identity Administration/Organization
        Method: POST /ECM/{path}/createOrganization
        Body fields: organizationname, username, primarycontact, comments, status, customproperty5, customproperty10, organizationtype, parentorganization, location, endpoints, roles, entitlements, users, owners
    """
    access_token = await get_token()
    payload: dict = {}
    if organizationname is not None:
        payload["organizationname"] = organizationname
    if username is not None:
        payload["username"] = username
    if primarycontact is not None:
        payload["primarycontact"] = primarycontact
    if comments is not None:
        payload["comments"] = comments
    if status is not None:
        payload["status"] = status
    if customproperty5 is not None:
        payload["customproperty5"] = customproperty5
    if customproperty10 is not None:
        payload["customproperty10"] = customproperty10
    if organizationtype is not None:
        payload["organizationtype"] = organizationtype
    if parentorganization is not None:
        payload["parentorganization"] = parentorganization
    if location is not None:
        payload["location"] = location
    if endpoints is not None:
        payload["endpoints"] = endpoints
    if roles is not None:
        payload["roles"] = roles
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/ECM/{path}/createOrganization"),
            json=payload,
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def update_organization(
    organizationname: Optional[Any] = None,
    username: Optional[Any] = None,
    primarycontact: Optional[Any] = None,
    comments: Optional[Any] = None,
    status: Optional[Any] = None,
    customproperty5: Optional[Any] = None,
    customproperty10: Optional[Any] = None,
    organizationtype: Optional[Any] = None,
    parentorganization: Optional[Any] = None,
    location: Optional[Any] = None,
    endpoints: Optional[Any] = None,
    roles: Optional[Any] = None,
    extra: Optional[dict] = None,
) -> dict:
    """
        This API updates an organization in SSM.

    The `Authorization` must have `Bearer` followed by `Token`.

    Mandatory params:

    `organizationname`,
    `username` - user who is updating the organization

    Opti

        Folder: 2.0 Identity Administration/Organization
        Method: PUT /ECM/{path}/updateOrganization
        Body fields: organizationname, username, primarycontact, comments, status, customproperty5, customproperty10, organizationtype, parentorganization, location, endpoints, roles, entitlements, users, owners
    """
    access_token = await get_token()
    payload: dict = {}
    if organizationname is not None:
        payload["organizationname"] = organizationname
    if username is not None:
        payload["username"] = username
    if primarycontact is not None:
        payload["primarycontact"] = primarycontact
    if comments is not None:
        payload["comments"] = comments
    if status is not None:
        payload["status"] = status
    if customproperty5 is not None:
        payload["customproperty5"] = customproperty5
    if customproperty10 is not None:
        payload["customproperty10"] = customproperty10
    if organizationtype is not None:
        payload["organizationtype"] = organizationtype
    if parentorganization is not None:
        payload["parentorganization"] = parentorganization
    if location is not None:
        payload["location"] = location
    if endpoints is not None:
        payload["endpoints"] = endpoints
    if roles is not None:
        payload["roles"] = roles
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.put(
            _url("/ECM/{path}/updateOrganization"),
            json=payload,
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def update_organization_users(
    organizationname: Optional[Any] = None,
    users: Optional[Any] = None,
    extra: Optional[dict] = None,
) -> dict:
    """
        This API adds or removes multiple users from the secondary organization in EIC.

    **Note**: You must enable the **Enable Multiple Organizations for a User** option from the **Global Configurations** pa

        Folder: 2.0 Identity Administration/Organization
        Method: POST /ECM/{path}/updateOrganizationUsers
        Body fields: organizationname, users
    """
    access_token = await get_token()
    payload: dict = {}
    if organizationname is not None:
        payload["organizationname"] = organizationname
    if users is not None:
        payload["users"] = users
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/ECM/{path}/updateOrganizationUsers"),
            json=payload,
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def get_organization(
    max: Optional[Any] = None,
    offset: Optional[Any] = None,
    orgquery: Optional[Any] = None,
    extra: Optional[dict] = None,
) -> dict:
    """
        This API returns a list of organizations in SSM.

    The `Authorization` must have `Bearer` followed by `Token`.

    Optional params:

    `organizationname`,
    `max`, `offset`

    `filtercriteria` - organizationnam

        Folder: 2.0 Identity Administration/Organization
        Method: GET /ECM/{path}/getOrganization
        Body fields: max, offset, orgQuery
    """
    access_token = await get_token()
    payload: dict = {}
    if max is not None:
        payload["max"] = max
    if offset is not None:
        payload["offset"] = offset
    if orgquery is not None:
        payload["orgQuery"] = orgquery
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.get(
            _url("/ECM/{path}/getOrganization"), headers=_headers(access_token)
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def delete_organization(
    username: Optional[Any] = None,
    organizationname: Optional[Any] = None,
    extra: Optional[dict] = None,
) -> dict:
    """
        This API deletes organization in SSM.

    The `Authorization` must have `Bearer` followed by `Token`.

    Mandatory params:

    `organizationname`,
    `username`

        Folder: 2.0 Identity Administration/Organization
        Method: POST /ECM/{path}/deleteOrganization
        Body fields: username, organizationname
    """
    access_token = await get_token()
    payload: dict = {}
    if username is not None:
        payload["username"] = username
    if organizationname is not None:
        payload["organizationname"] = organizationname
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/ECM/{path}/deleteOrganization"),
            json=payload,
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def get_list_of_connections(extra: Optional[dict] = None) -> dict:
    """
        This API returns list of Connections in SSM.

    The `Authorization` must have `Bearer` followed by `Token`.

    Optional params:
    `max`,`offset`,
    `connectiontype`,
    `connectionname`

        Folder: 2.0 Identity Administration/Connections
        Method: POST /ECM/{path}/getConnections
    """
    access_token = await get_token()
    payload: dict = {}
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/ECM/{path}/getConnections"),
            json=payload,
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def get_connections_details(extra: Optional[dict] = None) -> dict:
    """
        This API returns connection details in SSM.

    The `Authorization` must have `Bearer` followed by `Token`.

    Mandatory params:
    `connectiontype` or `connectionname`(if both are passed then connectio

        Folder: 2.0 Identity Administration/Connections
        Method: POST /ECM/{path}/v5/getConnectionDetails
    """
    access_token = await get_token()
    payload: dict = {}
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/ECM/{path}/v5/getConnectionDetails"),
            json=payload,
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def get_all_sav_roles(extra: Optional[dict] = None) -> dict:
    """
        This API returns all out-of-the-box (OOTB) and custom SAV roles along with their properties.

    The `Authorization` must have `Bearer` followed by `Token`.

    No params

        Folder: 2.0 Identity Administration/SAV Roles
        Method: GET /ECMv6/{path}/userms/savroles
    """
    access_token = await get_token()
    payload: dict = {}
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.get(
            _url("/ECMv6/{path}/userms/savroles"), headers=_headers(access_token)
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def get_users_associated_with_a_particular_sav_role(
    limit: Optional[Any] = None,
    offset: Optional[Any] = None,
    extra: Optional[dict] = None,
) -> dict:
    """
        This API returns a list of users associated with a particular SAV role.

    The `Authorization` must have `Bearer` followed by `Token`.

    Mandatory params:

    - `limit` : Specifies the number of retrieved r

        Folder: 2.0 Identity Administration/SAV Roles
        Method: GET /ECMv6/{path}/userms/savroles/ROLE_ADMIN/users
    """
    access_token = await get_token()
    payload: dict = {}
    if extra:
        payload.update(extra)
    query_params: dict = {}
    if limit is not None:
        query_params["limit"] = limit
    if offset is not None:
        query_params["offset"] = offset
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.get(
            _url("/ECMv6/{path}/userms/savroles/ROLE_ADMIN/users"),
            params=query_params,
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def createdataset(
    datasetname: Optional[Any] = None,
    displayname: Optional[Any] = None,
    description: Optional[Any] = None,
    attributeconfig: Optional[Any] = None,
    extra: Optional[dict] = None,
) -> dict:
    """
        This API is used to create a new dataset.

    The `Authorization` must have a `Bearer` followed by a `Token`.

    Mandatory parameters:
    `datasetname`
    `displayname`
    `attributeConfig`

    Optional parameters

        Folder: 2.0 Identity Administration/Dataset
        Method: POST /ECM/{path}/createDataset
        Body fields: datasetname, displayname, description, attributeConfig
    """
    access_token = await get_token()
    payload: dict = {}
    if datasetname is not None:
        payload["datasetname"] = datasetname
    if displayname is not None:
        payload["displayname"] = displayname
    if description is not None:
        payload["description"] = description
    if attributeconfig is not None:
        payload["attributeConfig"] = attributeconfig
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/ECM/{path}/createDataset"),
            json=payload,
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def getdatasetvalues(extra: Optional[dict] = None) -> dict:
    """
        This API is used to get the DatasetValues.
    The `Authorization` must have a `Bearer` followed by a `Token`.

    Mandatory parameters:
    `datasetname`

        Folder: 2.0 Identity Administration/Dataset
        Method: GET /ECM/{path}/getDatasetValues
    """
    access_token = await get_token()
    payload: dict = {}
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.get(
            _url("/ECM/{path}/getDatasetValues"), headers=_headers(access_token)
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def updatedatasetvalues(
    datasetname: Optional[Any] = None,
    locationcode: Optional[Any] = None,
    updateattributes: Optional[Any] = None,
    extra: Optional[dict] = None,
) -> dict:
    """
        This API is used to update the values of the DatasetValues.

    The `Authorization` must have a `Bearer` followed by a `Token`.

    Mandatory parameters:
    `datasetname`
    `updateattributes`

        Folder: 2.0 Identity Administration/Dataset
        Method: POST /ECM/{path}/updateDatasetValues
        Body fields: datasetname, locationCode, updateattributes
    """
    access_token = await get_token()
    payload: dict = {}
    if datasetname is not None:
        payload["datasetname"] = datasetname
    if locationcode is not None:
        payload["locationCode"] = locationcode
    if updateattributes is not None:
        payload["updateattributes"] = updateattributes
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/ECM/{path}/updateDatasetValues"),
            json=payload,
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def deletedataset(extra: Optional[dict] = None) -> dict:
    """
        This API is used to delete a dataset.

    The `Authorization` must have a `Bearer` followed by a `Token`.

    Mandatory parameters:

    `datasetname`

        Folder: 2.0 Identity Administration/Dataset
        Method: POST /ECM/{path}/deleteDataset
    """
    access_token = await get_token()
    payload: dict = {}
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/ECM/{path}/deleteDataset"),
            json=payload,
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def uploaddatasetcsv(extra: Optional[dict] = None) -> dict:
    """
        This API uploads the dataset from a comma-separated values (CSV) file into EIC.

    The `Authorization` must have a `Bearer` followed by a `Token`.

    **Mandatory Parameters:**

    - `datasetValuefile`: Provi

        Folder: 2.0 Identity Administration/Dataset
        Method: POST /ECM/{path}/uploadDatasetCSV
    """
    access_token = await get_token()
    payload: dict = {}
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/ECM/{path}/uploadDatasetCSV"),
            json=payload,
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}


@mcp.tool()
async def updatedataset(
    datasetname: Optional[Any] = None,
    displayname: Optional[Any] = None,
    description: Optional[Any] = None,
    datasetowner: Optional[Any] = None,
    extra: Optional[dict] = None,
) -> dict:
    """
        This API is used to update the Dataset details.

    The `Authorization` must have a `Bearer` followed by a `Token`.

    Mandatory parameters:

    `datasetname`

        Folder: 2.0 Identity Administration/Dataset
        Method: POST /ECM/{path}/updateDataset
        Body fields: datasetname, displayname, description, datasetowner
    """
    access_token = await get_token()
    payload: dict = {}
    if datasetname is not None:
        payload["datasetname"] = datasetname
    if displayname is not None:
        payload["displayname"] = displayname
    if description is not None:
        payload["description"] = description
    if datasetowner is not None:
        payload["datasetowner"] = datasetowner
    if extra:
        payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            _url("/ECM/{path}/updateDataset"),
            json=payload,
            headers=_headers(access_token),
        )
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}
