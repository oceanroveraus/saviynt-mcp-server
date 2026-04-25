"""
Saviynt EIC — 9.0 Password Reset
Auto-generated from Postman collection v24.2 (6 tools)
"""
from __future__ import annotations
from typing import Optional, Any
import httpx
from fastmcp import FastMCP
from saviynt_mcp.auth import get_token, _url, _headers

mcp = FastMCP("saviynt-password_reset")

@mcp.tool()
async def fetch_security_questions(extra: Optional[dict] = None) -> dict:
    """
    This API is used to get the Security Questions defined in SSM

Optional params: 

`max`,`offset`, `questiongroup`

The `Authorization` must have `Bearer` followed by `Token`.

    Folder: 9.0 Password Reset/Using SQA
    Method: POST /ECM/{path}/getSavSecurityQuestions
    """
    access_token = await get_token()
    payload: dict = {}
    if extra: payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(_url("/ECM/{path}/getSavSecurityQuestions"), json=payload, headers=_headers(access_token))
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}

@mcp.tool()
async def fetch_user_security_questions(username: Optional[Any] = None, extra: Optional[dict] = None) -> dict:
    """
    This API can be used to fetch the security questions selected by user during registration

Mandatory params: 

`username`
OR
`propertytosearch`- Any user property like email, manager, username, firstn

    Folder: 9.0 Password Reset/Using SQA
    Method: POST /ECM/{path}/fetchSavUserQuestions
    Body fields: username
    """
    access_token = await get_token()
    payload: dict = {}
    if username is not None: payload["username"] = username
    if extra: payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(_url("/ECM/{path}/fetchSavUserQuestions"), json=payload, headers=_headers(access_token))
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}

@mcp.tool()
async def validate_user_security_answers(propertytosearch: Optional[Any] = None, email: Optional[Any] = None, answers: Optional[Any] = None, extra: Optional[dict] = None) -> dict:
    """
    This API is used to validate the security answers of user with answers entered during registration

Mandatory params:

`answers` - list of questions and answers to be validated

`username` OR `propert

    Folder: 9.0 Password Reset/Using SQA
    Method: POST /ECM/{path}/validateSecurityAnswers
    Body fields: propertytosearch, email, answers
    """
    access_token = await get_token()
    payload: dict = {}
    if propertytosearch is not None: payload["propertytosearch"] = propertytosearch
    if email is not None: payload["email"] = email
    if answers is not None: payload["answers"] = answers
    if extra: payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(_url("/ECM/{path}/validateSecurityAnswers"), json=payload, headers=_headers(access_token))
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}

@mcp.tool()
async def create_security_questions(updateuser: Optional[Any] = None, question: Optional[Any] = None, description: Optional[Any] = None, questionorder: Optional[Any] = None, answerrequired: Optional[Any] = None, answereditable: Optional[Any] = None, defaultvalue: Optional[Any] = None, endpointfield: Optional[Any] = None, section: Optional[Any] = None, answertype: Optional[Any] = None, extra: Optional[dict] = None) -> dict:
    """
    This API is used to create security questions in Saviynt.

The `Authorization` must have `Bearer` followed by `Token`.

Mandatory params:

`question`

`endpointfield`

`section`

Optional Params:

`de

    Folder: 9.0 Password Reset/Using SQA
    Method: POST /ECM/{path}/createSavSecurityQuestions
    Body fields: updateuser, question, description, questionorder, answerrequired, answereditable, defaultvalue, endpointfield, section, answertype
    """
    access_token = await get_token()
    payload: dict = {}
    if updateuser is not None: payload["updateuser"] = updateuser
    if question is not None: payload["question"] = question
    if description is not None: payload["description"] = description
    if questionorder is not None: payload["questionorder"] = questionorder
    if answerrequired is not None: payload["answerrequired"] = answerrequired
    if answereditable is not None: payload["answereditable"] = answereditable
    if defaultvalue is not None: payload["defaultvalue"] = defaultvalue
    if endpointfield is not None: payload["endpointfield"] = endpointfield
    if section is not None: payload["section"] = section
    if answertype is not None: payload["answertype"] = answertype
    if extra: payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(_url("/ECM/{path}/createSavSecurityQuestions"), json=payload, headers=_headers(access_token))
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}

@mcp.tool()
async def create_password_policy(policyname: Optional[Any] = None, description: Optional[Any] = None, scope: Optional[Any] = None, regex: Optional[Any] = None, maxrepetedcharacters: Optional[Any] = None, minimumnumericcharacters: Optional[Any] = None, minimumspecialcharacter: Optional[Any] = None, minimumalphanumericcharacters: Optional[Any] = None, minimumuniquecharacters: Optional[Any] = None, minimumalphabetcharacters: Optional[Any] = None, minimumuppercasecharacters: Optional[Any] = None, minimumlowercasecharacters: Optional[Any] = None, extra: Optional[dict] = None) -> dict:
    """
    This API creates a password policy for your organization.

The `Authorization` must have a `Bearer` followed by a `Token`.

**Mandatory Parameters**:

- `policyname`: Specify a unique name for the pol

    Folder: 9.0 Password Reset/Password Policy
    Method: POST /ECM/{path}/createSavPasswordPolicy
    Body fields: policyname, description, scope, regex, maxrepetedcharacters, minimumnumericcharacters, minimumspecialcharacter, minimumalphanumericcharacters, minimumuniquecharacters, minimumalphabetcharacters, minimumuppercasecharacters, minimumlowercasecharacters, disallowlastpassword, useblacklistdictionary, blacklistedattributes
    """
    access_token = await get_token()
    payload: dict = {}
    if policyname is not None: payload["policyname"] = policyname
    if description is not None: payload["description"] = description
    if scope is not None: payload["scope"] = scope
    if regex is not None: payload["regex"] = regex
    if maxrepetedcharacters is not None: payload["maxrepetedcharacters"] = maxrepetedcharacters
    if minimumnumericcharacters is not None: payload["minimumnumericcharacters"] = minimumnumericcharacters
    if minimumspecialcharacter is not None: payload["minimumspecialcharacter"] = minimumspecialcharacter
    if minimumalphanumericcharacters is not None: payload["minimumalphanumericcharacters"] = minimumalphanumericcharacters
    if minimumuniquecharacters is not None: payload["minimumuniquecharacters"] = minimumuniquecharacters
    if minimumalphabetcharacters is not None: payload["minimumalphabetcharacters"] = minimumalphabetcharacters
    if minimumuppercasecharacters is not None: payload["minimumuppercasecharacters"] = minimumuppercasecharacters
    if minimumlowercasecharacters is not None: payload["minimumlowercasecharacters"] = minimumlowercasecharacters
    if extra: payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(_url("/ECM/{path}/createSavPasswordPolicy"), json=payload, headers=_headers(access_token))
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}

@mcp.tool()
async def change_user_password(extra: Optional[dict] = None) -> dict:
    """
    This API reset the password for a user in EIC. Considering the input parameters, the value of the new password should be supplied as Password and the Username should correspond to the user whose passw

    Folder: 9.0 Password Reset
    Method: POST /ECM/{path}/changePassword
    """
    access_token = await get_token()
    payload: dict = {}
    if extra: payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(_url("/ECM/{path}/changePassword"), json=payload, headers=_headers(access_token))
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}
