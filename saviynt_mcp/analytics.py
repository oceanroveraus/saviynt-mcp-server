"""
Saviynt EIC — 3.0 Analytics
Auto-generated from Postman collection v24.2 (10 tools)
"""
from __future__ import annotations
from typing import Optional, Any
import httpx
from fastmcp import FastMCP
from saviynt_mcp.auth import get_token, _url, _headers

mcp = FastMCP("saviynt-analytics")

@mcp.tool()
async def fetch_list_of_analytics(application: Optional[Any] = "System1", category: Optional[Any] = None, extra: Optional[dict] = None) -> dict:
    """
    This operation fetches a list of Analytic Controls by `Category` or `Application` ("EndpointName"). 

Optional params:
`application`,
`category`,
`max`,
`offset`

The `Authorization` must have `Bearer

    Folder: 3.0 Analytics
    Method: POST /ECM/{path}/fetchControlList
    Body fields: application, category
    """
    access_token = await get_token()
    payload: dict = {}
    if application is not None: payload["application"] = application
    if category is not None: payload["category"] = category
    if extra: payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(_url("/ECM/{path}/fetchControlList"), json=payload, headers=_headers(access_token))
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}

@mcp.tool()
async def fetch_analytics_details(extra: Optional[dict] = None) -> dict:
    """
    This web service API is used to fetch the details of analytics controls.

The `Authorization` must have `Bearer` followed by `Token`. 

Mandatory params: 
`controlId` - this is the ANALYTICSKEY


    Folder: 3.0 Analytics
    Method: POST /{path}/fetchControlDetails
    """
    access_token = await get_token()
    payload: dict = {}
    if extra: payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(_url("/{path}/fetchControlDetails"), json=payload, headers=_headers(access_token))
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}

@mcp.tool()
async def run_analytics_controls(jobgroup: Optional[Any] = "Analytics", jobname: Optional[Any] = "AnalyticsJob", analyticscategories: Optional[Any] = "###ALL###", extra: Optional[dict] = None) -> dict:
    """
    This API is used to run analytics job.

The `Authorization` must have `Bearer` followed by `Token`.

Mandatory params: 
`jobgroup`,
`jobname`,
`analyticsCategories` (start and end with ###)

Optional 

    Folder: 3.0 Analytics
    Method: POST /ECM/{path}/runAnalyticsControls
    Body fields: jobgroup, jobname, analyticsCategories
    """
    access_token = await get_token()
    payload: dict = {}
    if jobgroup is not None: payload["jobgroup"] = jobgroup
    if jobname is not None: payload["jobname"] = jobname
    if analyticscategories is not None: payload["analyticsCategories"] = analyticscategories
    if extra: payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(_url("/ECM/{path}/runAnalyticsControls"), json=payload, headers=_headers(access_token))
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}

@mcp.tool()
async def fetch_runtime_controls_data(analyticsid: Optional[Any] = "82", max: Optional[Any] = "10", offset: Optional[Any] = "0", loggedinuser: Optional[Any] = "admin", attributes: Optional[Any] = {'manager': '4', 'username': 'johndoe'}, extra: Optional[dict] = None) -> dict:
    """
    This API is used to fetch runtime analytics data from SSM.

The `Authorization` must have `Bearer` followed by `Token`.

Mandatory params: 
`analyticsid` ***OR*** `analyticsname`,
`attributes` - runti

    Folder: 3.0 Analytics
    Method: POST /ECM/{path}/fetchRuntimeControlsData
    Body fields: analyticsid, max, offset, loggedinuser, attributes
    """
    access_token = await get_token()
    payload: dict = {}
    if analyticsid is not None: payload["analyticsid"] = analyticsid
    if max is not None: payload["max"] = max
    if offset is not None: payload["offset"] = offset
    if loggedinuser is not None: payload["loggedinuser"] = loggedinuser
    if attributes is not None: payload["attributes"] = attributes
    if extra: payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(_url("/ECM/{path}/fetchRuntimeControlsData"), json=payload, headers=_headers(access_token))
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}

@mcp.tool()
async def fetch_runtime_controls_data_v2(requestor: Optional[Any] = "admin", analyticsname: Optional[Any] = "Direct Reports Runtime1", analyticsid: Optional[Any] = "121601", attributes: Optional[Any] = {'statuskey': '0'}, max: Optional[Any] = "10", offset: Optional[Any] = "15", extra: Optional[dict] = None) -> dict:
    """
    This API is used to fetch runtime analytics data from ES.

The `Authorization` must have `Bearer` followed by `Token`.

Mandatory params: 
`analyticsid` ***OR*** `analyticsname`((if both are passed th

    Folder: 3.0 Analytics
    Method: POST /ECM/{path}/fetchRuntimeControlsDataV2
    Body fields: requestor, analyticsname, analyticsid, attributes, max, offset
    """
    access_token = await get_token()
    payload: dict = {}
    if requestor is not None: payload["requestor"] = requestor
    if analyticsname is not None: payload["analyticsname"] = analyticsname
    if analyticsid is not None: payload["analyticsid"] = analyticsid
    if attributes is not None: payload["attributes"] = attributes
    if max is not None: payload["max"] = max
    if offset is not None: payload["offset"] = offset
    if extra: payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(_url("/ECM/{path}/fetchRuntimeControlsDataV2"), json=payload, headers=_headers(access_token))
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}

@mcp.tool()
async def fetch_list_of_analytics_es(searchcriteria: Optional[Any] = {'analyticsid': '9', 'risk': 'Medium', 'category': 'Usage', 'status': 'Active', 'analyticsname': 'testESQuery', 'owner': 'awsadmin', 'usergroup': 'BusinessOwner', 'tags': 'Tagname', 'description': 'desc', 'recommendations': 'comm'}, max: Optional[Any] = "1", offset: Optional[Any] = "0", loggedinuser: Optional[Any] = "admin", extra: Optional[dict] = None) -> dict:
    """
    This method fetches a list of Analytic Controls in Elastic and support the usage of GET and POST methods.

It is recommended to use the POST method.

Optional params:

`searchcriteria`: analytics para

    Folder: 3.0 Analytics
    Method: GET /ECM/{path}/fetchControlListES
    Body fields: searchcriteria, max, offset, loggedinuser
    """
    access_token = await get_token()
    payload: dict = {}
    if searchcriteria is not None: payload["searchcriteria"] = searchcriteria
    if max is not None: payload["max"] = max
    if offset is not None: payload["offset"] = offset
    if loggedinuser is not None: payload["loggedinuser"] = loggedinuser
    if extra: payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.get(_url("/ECM/{path}/fetchControlListES"), headers=_headers(access_token))
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}

@mcp.tool()
async def fetch_analytics_details_es(analyticsid: Optional[Any] = "4222", max: Optional[Any] = "100", offset: Optional[Any] = "0", loggedinuser: Optional[Any] = "admin", extra: Optional[dict] = None) -> dict:
    """
    This web service API is used to fetch the details of analytics controls ES, includes the Offset value in the response, and supports the usage of GET and POST methods.

It is recommended to use the POS

    Folder: 3.0 Analytics
    Method: GET /ECM/{path}/fetchControlDetailsES
    Body fields: analyticsid, max, offset, loggedinuser
    """
    access_token = await get_token()
    payload: dict = {}
    if analyticsid is not None: payload["analyticsid"] = analyticsid
    if max is not None: payload["max"] = max
    if offset is not None: payload["offset"] = offset
    if loggedinuser is not None: payload["loggedinuser"] = loggedinuser
    if extra: payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.get(_url("/ECM/{path}/fetchControlDetailsES"), headers=_headers(access_token))
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}

@mcp.tool()
async def run_analytics_controls_es(jobgroup: Optional[Any] = "Analytics", jobname: Optional[Any] = "AnalyticsESJob", analyticsid: Optional[Any] = "6", extra: Optional[dict] = None) -> dict:
    """
    This API is used to run analytics ES job.

The `Authorization` must have `Bearer` followed by `Token`.

Mandatory params: 
`jobgroup`,
`jobname`,
`analyticsid` ***OR*** `analyticsname` ***OR*** `analy

    Folder: 3.0 Analytics
    Method: POST /ECM/{path}/runAnalyticsControls
    Body fields: jobgroup, jobname, analyticsid
    """
    access_token = await get_token()
    payload: dict = {}
    if jobgroup is not None: payload["jobgroup"] = jobgroup
    if jobname is not None: payload["jobname"] = jobname
    if analyticsid is not None: payload["analyticsid"] = analyticsid
    if extra: payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(_url("/ECM/{path}/runAnalyticsControls"), json=payload, headers=_headers(access_token))
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}

@mcp.tool()
async def fetch_control_attributes(analyticstype: Optional[Any] = "DB", id: Optional[Any] = "61", offset: Optional[Any] = "0", max: Optional[Any] = "1", extra: Optional[dict] = None) -> dict:
    """
    This API is used for fetching the details of dynamic attributes associated with an analytics control. This can be used for both Elasticsearch and Database analytics.

The `Authorization` must have `Be

    Folder: 3.0 Analytics
    Method: POST /ECM/{path}/fetchControlAttributes
    Body fields: analyticstype, id, offset, max
    """
    access_token = await get_token()
    payload: dict = {}
    if analyticstype is not None: payload["analyticstype"] = analyticstype
    if id is not None: payload["id"] = id
    if offset is not None: payload["offset"] = offset
    if max is not None: payload["max"] = max
    if extra: payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(_url("/ECM/{path}/fetchControlAttributes"), json=payload, headers=_headers(access_token))
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}

@mcp.tool()
async def fetch_control_details_es(analyticsid: Optional[Any] = "18", offset: Optional[Any] = "990", max: Optional[Any] = "600", extra: Optional[dict] = None) -> dict:
    """
    This API performs the action specified under the `Default_Action_For_Analytics` parameter and retrieves records starting from the offset.

This API can return the response even if the `offset` paramet

    Folder: 3.0 Analytics
    Method: POST /{path}/fetchControlDetailsES
    Body fields: analyticsid, offset, max
    """
    access_token = await get_token()
    payload: dict = {}
    if analyticsid is not None: payload["analyticsid"] = analyticsid
    if offset is not None: payload["offset"] = offset
    if max is not None: payload["max"] = max
    if extra: payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(_url("/{path}/fetchControlDetailsES"), json=payload, headers=_headers(access_token))
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}
