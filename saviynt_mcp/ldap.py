"""
Saviynt EIC — 12.0 LDAP
Auto-generated from Postman collection v24.2 (7 tools)
"""
from __future__ import annotations
from typing import Optional, Any
import httpx
from fastmcp import FastMCP
from saviynt_mcp.auth import get_token, _url, _headers

mcp = FastMCP("saviynt-ldap")

@mcp.tool()
async def create_user_1(email: Optional[Any] = "john.doe@saviynt.com", password: Optional[Any] = "Password1", lastname: Optional[Any] = "Doe", firstname: Optional[Any] = "John", securityquestionone: Optional[Any] = "What is your pet name?", securityanswerone: Optional[Any] = "Tommy", securityquestiontwo: Optional[Any] = "What is your place of birth?", securityanswertwo: Optional[Any] = "Los Angeles", securityquestionthree: Optional[Any] = "What is your favorite color?", securityanswerthree: Optional[Any] = "Orange", multivaluesecurityattributes: Optional[Any] = ['MV1', 'MV2', 'Mv3'], extra: Optional[dict] = None) -> dict:
    """
    This method create user in LDAP via SSM

The `Authorization` must have `Bearer` followed by `Token`

    Folder: 12.0 LDAP
    Method: POST /ECM/api/v2/createUser
    Body fields: email, password, lastname, firstname, securityQuestionOne, securityAnswerOne, securityQuestionTwo, securityAnswerTwo, securityQuestionThree, securityAnswerThree, multiValueSecurityAttributes
    """
    access_token = await get_token()
    payload: dict = {}
    if email is not None: payload["email"] = email
    if password is not None: payload["password"] = password
    if lastname is not None: payload["lastname"] = lastname
    if firstname is not None: payload["firstname"] = firstname
    if securityquestionone is not None: payload["securityQuestionOne"] = securityquestionone
    if securityanswerone is not None: payload["securityAnswerOne"] = securityanswerone
    if securityquestiontwo is not None: payload["securityQuestionTwo"] = securityquestiontwo
    if securityanswertwo is not None: payload["securityAnswerTwo"] = securityanswertwo
    if securityquestionthree is not None: payload["securityQuestionThree"] = securityquestionthree
    if securityanswerthree is not None: payload["securityAnswerThree"] = securityanswerthree
    if multivaluesecurityattributes is not None: payload["multiValueSecurityAttributes"] = multivaluesecurityattributes
    if extra: payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(_url("/ECM/api/v2/createUser"), json=payload, headers=_headers(access_token))
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}

@mcp.tool()
async def get_user(propertytosearch: Optional[Any] = None, email: Optional[Any] = None, extra: Optional[dict] = None) -> dict:
    """
    This method search for users in LDAP via SSM

The `Authorization` must have `Bearer` followed by `Token`

Mandatory params: 

`username`
OR
`propertytosearch`- Any user property like email, manager, u

    Folder: 12.0 LDAP
    Method: GET /ECM/api/v2/getUser
    """
    access_token = await get_token()
    payload: dict = {}
    if extra: payload.update(extra)
    query_params: dict = {}
    if propertytosearch is not None: query_params["propertytosearch"] = propertytosearch
    if email is not None: query_params["email"] = email
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.get(_url("/ECM/api/v2/getUser"), params=query_params, headers=_headers(access_token))
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}

@mcp.tool()
async def fetch_user_questions(propertytosearch: Optional[Any] = None, email: Optional[Any] = None, extra: Optional[dict] = None) -> dict:
    """
    This method can be used to fetch security questions of user from LDAP via SSM

Mandatory params: 

`username`
OR
`propertytosearch`- Any user property like email, manager, username, firstname, lastnam

    Folder: 12.0 LDAP
    Method: GET /ECM/api/v2/fetchUserQuestions
    """
    access_token = await get_token()
    payload: dict = {}
    if extra: payload.update(extra)
    query_params: dict = {}
    if propertytosearch is not None: query_params["propertytosearch"] = propertytosearch
    if email is not None: query_params["email"] = email
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.get(_url("/ECM/api/v2/fetchUserQuestions"), params=query_params, headers=_headers(access_token))
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}

@mcp.tool()
async def validate_user_security_answers_1(propertytosearch: Optional[Any] = "email", email: Optional[Any] = "john.doe@saviynt.com", answers: Optional[Any] = [{'question': 'What is your pet name?', 'answer': 'Tommy'}, {'question': 'What is your place of birth?', 'answer': 'Los Angeles'}, {'question': 'What is your favorite color?', 'answer': 'Orange'}], extra: Optional[dict] = None) -> dict:
    """
    This method is used to validate the security answers of user from LDAP via SSM

Mandatory params:

`answers` - list of questions and answers to be validated

`username` OR `propertytosearch` - Any use

    Folder: 12.0 LDAP
    Method: POST /ECM/api/v2/validateAnswers
    Body fields: propertytosearch, email, answers
    """
    access_token = await get_token()
    payload: dict = {}
    if propertytosearch is not None: payload["propertytosearch"] = propertytosearch
    if email is not None: payload["email"] = email
    if answers is not None: payload["answers"] = answers
    if extra: payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(_url("/ECM/api/v2/validateAnswers"), json=payload, headers=_headers(access_token))
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}

@mcp.tool()
async def update_user_1(propertytosearch: Optional[Any] = "email", email: Optional[Any] = "john.doe@saviynt.com", firstname: Optional[Any] = "John-upd", extra: Optional[dict] = None) -> dict:
    """
    This method update user in LDAP via SSM

The `Authorization` must have `Bearer` followed by `Token`

Mandatory params: 

`propertytosearch`- Any user property like email, manager, username, firstname,

    Folder: 12.0 LDAP
    Method: PUT /ECM/api/v2/updateUser
    Body fields: propertytosearch, email, firstname
    """
    access_token = await get_token()
    payload: dict = {}
    if propertytosearch is not None: payload["propertytosearch"] = propertytosearch
    if email is not None: payload["email"] = email
    if firstname is not None: payload["firstname"] = firstname
    if extra: payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.put(_url("/ECM/api/v2/updateUser"), json=payload, headers=_headers(access_token))
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}

@mcp.tool()
async def change_password(propertytosearch: Optional[Any] = "email", email: Optional[Any] = "john.doe@saviynt.com", password: Optional[Any] = "Password1upd", extra: Optional[dict] = None) -> dict:
    """
    This method change password for user in LDAP via SSM

The `Authorization` must have `Bearer` followed by `Token`

Mandatory params: 

`username`
OR
`propertytosearch`- Any user property like email, ma

    Folder: 12.0 LDAP
    Method: PUT /ECM/api/v2/changePassword
    Body fields: propertytosearch, email, password
    """
    access_token = await get_token()
    payload: dict = {}
    if propertytosearch is not None: payload["propertytosearch"] = propertytosearch
    if email is not None: payload["email"] = email
    if password is not None: payload["password"] = password
    if extra: payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.put(_url("/ECM/api/v2/changePassword"), json=payload, headers=_headers(access_token))
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}

@mcp.tool()
async def authenticate_user_1(propertytosearch: Optional[Any] = "email", email: Optional[Any] = "john.doe@saviynt.com", password: Optional[Any] = "Password1upd", extra: Optional[dict] = None) -> dict:
    """
    This method will authenticate user in LDAP via SSM.

The `Authorization` must have `Bearer` followed by `Token`

Mandatory params: 

`username`
OR
`propertytosearch`- Any user property like email, man

    Folder: 12.0 LDAP
    Method: POST /ECM/api/v2/authenticateUser
    Body fields: propertytosearch, email, password
    """
    access_token = await get_token()
    payload: dict = {}
    if propertytosearch is not None: payload["propertytosearch"] = propertytosearch
    if email is not None: payload["email"] = email
    if password is not None: payload["password"] = password
    if extra: payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(_url("/ECM/api/v2/authenticateUser"), json=payload, headers=_headers(access_token))
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}
