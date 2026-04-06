"""
Saviynt EIC — 10.0 Common Utilities
Auto-generated from Postman collection v24.2 (14 tools)
"""
from __future__ import annotations
from typing import Optional, Any
import httpx
from fastmcp import FastMCP
from saviynt_mcp.auth import get_token, _url, _headers

mcp = FastMCP("saviynt-common_utilities")

@mcp.tool()
async def create_and_update_trigger(extra: Optional[dict] = None) -> dict:
    """
    This API call can be used to create and update a trigger for a particular "jobgroup" in SSM.

The `Authorization` must have `Bearer` followed by `Token`.

Mandatory params:

`jobname`

`triggername`



    Folder: 10.0 Common Utilities/Job Control
    Method: POST /{path}/createUpdateTrigger
    """
    access_token = await get_token()
    payload: dict = {}
    if extra: payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(_url("/{path}/createUpdateTrigger"), json=payload, headers=_headers(access_token))
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}

@mcp.tool()
async def check_job_status(extra: Optional[dict] = None) -> dict:
    """
    This API is used to fetch the status of any job other that Data Import Job.

The `Authorization` must have `Bearer` followed by `Token`. 

Mandatory params: 
`jobgroup`,
`jobname`

    Folder: 10.0 Common Utilities/Job Control
    Method: POST /ECM/{path}/checkJobStatus
    """
    access_token = await get_token()
    payload: dict = {}
    if extra: payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(_url("/ECM/{path}/checkJobStatus"), json=payload, headers=_headers(access_token))
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}

@mcp.tool()
async def delete_trigger(triggername: Optional[Any] = "TCAPI", jobname: Optional[Any] = "TriggerChainJob", jobgroup: Optional[Any] = "utility", extra: Optional[dict] = None) -> dict:
    """
    This API call can be used to delete a trigger for a particular "jobgroup" in SSM.

The `Authorization` must have `Bearer` followed by `Token`. 

Mandatory params: 

`jobname`

Optional params:

    Folder: 10.0 Common Utilities/Job Control
    Method: POST /ECM/{path}/deleteTrigger
    Body fields: triggername, jobname, jobgroup
    """
    access_token = await get_token()
    payload: dict = {}
    if triggername is not None: payload["triggername"] = triggername
    if jobname is not None: payload["jobname"] = jobname
    if jobgroup is not None: payload["jobgroup"] = jobgroup
    if extra: payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(_url("/ECM/{path}/deleteTrigger"), json=payload, headers=_headers(access_token))
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}

@mcp.tool()
async def run_job_trigger(extra: Optional[dict] = None) -> dict:
    """
    This API call can be used to run a job trigger in SSM.

The following cases illustrate different scenarios on the usage of the `analyticsAdvanceQuery` parameter in the API:

Case 1: When you configure

    Folder: 10.0 Common Utilities/Job Control
    Method: POST /{path}/runJobTrigger
    """
    access_token = await get_token()
    payload: dict = {}
    if extra: payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(_url("/{path}/runJobTrigger"), json=payload, headers=_headers(access_token))
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}

@mcp.tool()
async def fetch_job_metadata(jobname: Optional[Any] = "TestConnectionsJob", triggername: Optional[Any] = "testconn", jobstartdate: Optional[Any] = "2020-01-17 07:57:34", extra: Optional[dict] = None) -> dict:
    """
    This API call return job metadata for the last run of a job in SSM.

The `Authorization` must have `Bearer` followed by `Token`. 

Mandatory params: 

`jobname`

Optional params:

`triggerna

    Folder: 10.0 Common Utilities/Job Control
    Method: POST /ECM/{path}/fetchJobMetadata
    Body fields: jobname, triggername, jobstartdate
    """
    access_token = await get_token()
    payload: dict = {}
    if jobname is not None: payload["jobname"] = jobname
    if triggername is not None: payload["triggername"] = triggername
    if jobstartdate is not None: payload["jobstartdate"] = jobstartdate
    if extra: payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(_url("/ECM/{path}/fetchJobMetadata"), json=payload, headers=_headers(access_token))
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}

@mcp.tool()
async def createtrigger(extra: Optional[dict] = None) -> dict:
    """
    createTrigger

    Folder: 10.0 Common Utilities/Job Control
    Method: POST /{path}/createTriggers
    """
    access_token = await get_token()
    payload: dict = {}
    if extra: payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(_url("/{path}/createTriggers"), json=payload, headers=_headers(access_token))
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}

@mcp.tool()
async def resumepausejobs(action: Optional[Any] = "RESUME", triggername: Optional[Any] = "GDPR", jobname: Optional[Any] = "ArchiveJob,TriggerChainJob", extra: Optional[dict] = None) -> dict:
    """
    Starting with Release v23.10, the resumePauseJobs API enables you to pause jobs based on their job type and job name.

When a job is paused, its status is displayed as Paused on the Job Control Panel 

    Folder: 10.0 Common Utilities/Job Control
    Method: POST /{path}/resumePauseJobs
    Body fields: action, triggername, jobname
    """
    access_token = await get_token()
    payload: dict = {}
    if action is not None: payload["action"] = action
    if triggername is not None: payload["triggername"] = triggername
    if jobname is not None: payload["jobname"] = jobname
    if extra: payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(_url("/{path}/resumePauseJobs"), json=payload, headers=_headers(access_token))
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}

@mcp.tool()
async def upload_new_file(extra: Optional[dict] = None) -> dict:
    """
    This API call can be used to upload the file in a specific location based on the property `job.ecm.imp.file.path` in InternalConfig.groovy.

The `Authorization` must have `Bearer` followed by `Token`.

    Folder: 10.0 Common Utilities/File Directory/Datafiles
    Method: POST /ECM/{path}/uploadSchemaFile
    """
    access_token = await get_token()
    payload: dict = {}
    if extra: payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(_url("/ECM/{path}/uploadSchemaFile"), json=payload, headers=_headers(access_token))
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}

@mcp.tool()
async def upload_new_file_1(extra: Optional[dict] = None) -> dict:
    """
    This API call can be used to upload the file in a specific location based on the property `job.ecm.savfile.path` in InternalConfig.groovy.

The `Authorization` must have `Bearer` followed by `Token`. 

    Folder: 10.0 Common Utilities/File Directory/SAV
    Method: POST /ECM/{path}/uploadSchemaFile
    """
    access_token = await get_token()
    payload: dict = {}
    if extra: payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(_url("/ECM/{path}/uploadSchemaFile"), json=payload, headers=_headers(access_token))
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}

@mcp.tool()
async def test_connection(extra: Optional[dict] = None) -> dict:
    """
    This API is used to save and test a connection.

The `Authorization` must have `Bearer` followed by `Token`.

Mandatory params:

`connectiontype, connectionName` _**OR**_ `connectionkey`(if both are p

    Folder: 10.0 Common Utilities
    Method: POST /ECM/{path}/testConnection
    """
    access_token = await get_token()
    payload: dict = {}
    if extra: payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(_url("/ECM/{path}/testConnection"), json=payload, headers=_headers(access_token))
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}

@mcp.tool()
async def import_application_data(extra: Optional[dict] = None) -> dict:
    """
    This API is used to run import data job for a specific application

The `Authorization` must have `Bearer` followed by `Token`

Mandatory params: 

`systemname`,
`connectiontype`,
`connectionN

    Folder: 10.0 Common Utilities
    Method: POST /ECM/{path}/importData
    """
    access_token = await get_token()
    payload: dict = {}
    if extra: payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(_url("/ECM/{path}/importData"), json=payload, headers=_headers(access_token))
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}

@mcp.tool()
async def check_import_status(extra: Optional[dict] = None) -> dict:
    """
    This API is used to check the status of data import job. 

Note: that at a time, only one import job can be run.

The `Authorization` must have `Bearer` followed by `Token`

No params

    Folder: 10.0 Common Utilities
    Method: POST /ECM/{path}/checkImportStatus
    """
    access_token = await get_token()
    payload: dict = {}
    if extra: payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(_url("/ECM/{path}/checkImportStatus"), json=payload, headers=_headers(access_token))
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}

@mcp.tool()
async def force_complete(extra: Optional[dict] = None) -> dict:
    """
    This API is used to terminate data import job.

The `Authorization` must have `Bearer` followed by `Token`. 

No params

    Folder: 10.0 Common Utilities
    Method: POST /ECM/{path}/forceComplete
    """
    access_token = await get_token()
    payload: dict = {}
    if extra: payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(_url("/ECM/{path}/forceComplete"), json=payload, headers=_headers(access_token))
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}

@mcp.tool()
async def send_email(extra: Optional[dict] = None) -> dict:
    """
    This API can be used send an email from SSM.

The `Authorization` must have `Bearer` followed by `Token`. 

Note: Configure SMTP in SSM before using this API. 

Mandatory params: 

`to`,
`fro

    Folder: 10.0 Common Utilities
    Method: POST /ECM/{path}/sendEmail
    """
    access_token = await get_token()
    payload: dict = {}
    if extra: payload.update(extra)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(_url("/ECM/{path}/sendEmail"), json=payload, headers=_headers(access_token))
    try:
        return resp.json()
    except Exception:
        return {"status_code": resp.status_code, "text": resp.text}
