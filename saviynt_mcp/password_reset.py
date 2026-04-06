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
async def fetch_user_security_questions(username: Optional[Any] = "johndoe", extra: Optional[dict] = None) -> dict:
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
async def validate_user_security_answers(propertytosearch: Optional[Any] = "email", email: Optional[Any] = "john.doe@saviynt.com", answers: Optional[Any] = [{'question': 'What is your first Pet name?', 'answer': 'kitty'}, {'question': 'What is your favorite food?', 'answer': 'food'}], extra: Optional[dict] = None) -> dict:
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
async def create_security_questions(updateuser: Optional[Any] = "awsadmin", question: Optional[Any] = "what is your employeeid?", description: Optional[Any] = "desc....api", questionorder: Optional[Any] = "3", answerrequired: Optional[Any] = "true", answereditable: Optional[Any] = "false", defaultvalue: Optional[Any] = "sav123", endpointfield: Optional[Any] = "customproperty29", section: Optional[Any] = "Application Type", answertype: Optional[Any] = "radio", extra: Optional[dict] = None) -> dict:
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
async def create_password_policy(policyname: Optional[Any] = "ApplicationPolicyAD", description: Optional[Any] = "desc", scope: Optional[Any] = "APPLICATION", regex: Optional[Any] = "^[a-zA-Z0-9]{6,14}$", maxrepetedcharacters: Optional[Any] = "1", minimumnumericcharacters: Optional[Any] = "2", minimumspecialcharacter: Optional[Any] = "3", minimumalphanumericcharacters: Optional[Any] = "4", minimumuniquecharacters: Optional[Any] = "5", minimumalphabetcharacters: Optional[Any] = "6", minimumuppercasecharacters: Optional[Any] = "7", minimumlowercasecharacters: Optional[Any] = "8", extra: Optional[dict] = None) -> dict:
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
