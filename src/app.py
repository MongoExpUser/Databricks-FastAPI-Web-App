# A Simple FaatAPI Web App with 4 Endpoints
# Can add more endpoints, as deem necessary

import os
from fastapi import FastAPI, HTTPException
from databricks.sdk import WorkspaceClient
from databricks.sdk.errors import DatabricksError
from fastapi.responses import HTMLResponse, JSONResponse

app = FastAPI(title="FastAPI App on Databricks")

# Automatically authenticates using the Databricks App's Service Principal
# Unified authentication (env vars, Databricks App identity, or CLI profile)
w = WorkspaceClient()


@app.get("/", response_class=HTMLResponse)
async def root():
    """App root (home)"""
    try:
        return """
            <!DOCTYPE html>
            <html lang="en">
            <head>
              <meta charset="UTF-8">
              <meta name="viewport" content="width=device-width, initial-scale=1.0">
              <title> FastAPI App On Databricks Data Intelligence Platform </title>
            </head>
            <body>
                <center>
                    <br>
                    <h1> Welcome to FastAPI App On </h1> 
                    <br>
                    <h2> Databricks Data Intelligence Platform (DDIP) </h2>
                </center>
            </body>
            </html>
        """
    except(DatabricksError) as error:
        raise HTTPException(status_code=500, detail=str(error))
        

@app.get("/api/health", response_class=JSONResponse)
def health_check():
    """Get App health status and return as JSON."""
    try:
        return { "status": "healthy" }
    except(DatabricksError) as error:
        raise HTTPException(status_code=500, detail=str(error))


@app.get("/api/warehouses/details", response_class=JSONResponse)
def list_warehouses():
    """Get details of warehouses using the Databricks SDK and return them as JSON."""
    try:
        warehouses = w.warehouses.list()
        return [
            {
                "id": wh.id,
                "name": wh.name,
                "state": wh.state.value if wh.state else None,
            }
            for wh in warehouses
        ]
    except(DatabricksError) as error:
        raise HTTPException(status_code=500, detail=str(error))


@app.get("/api/lakebases/details")
def list_lakebase_projects():
    """Get details of all lakebase autoscaling projects using the Databricks SDK and return them as JSON."""
    try:
        projects = w.postgres.list_projects()
        return {
            "projects": [
                {
                    "name": pj.name,
                    "uid": pj.uid,
                    "display_name": pj.status.display_name if pj.status else None,
                    "pg_version": pj.status.pg_version if pj.status else None,
                    # "owner": pj.status.owner if pj.status else None,
                }
                for pj in projects
            ]
        }
    except(DatabricksError) as error:
        raise HTTPException(status_code=500, detail=str(error))


# Add more endpoints, as deem necessary

