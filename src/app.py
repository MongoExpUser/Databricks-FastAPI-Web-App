# A Simple Faat-API Web App with 3 Endpoints

import os
from fastapi import FastAPI, HTTPException
from databricks.sdk import WorkspaceClient
from fastapi.responses import HTMLResponse, JSONResponse

app = FastAPI(title="FastAPI App on Databricks")

# Automatically authenticates using the Databricks App's Service Principal
w = WorkspaceClient()


@app.get("/", response_class=HTMLResponse)
async def root():
    """ Get App root. """
    return """
        <!DOCTYPE html>
        <html lang="en">
        <head>
          <meta charset="UTF-8">
          <meta name="viewport" content="width=device-width, initial-scale=1.0">
          <title> FastAPI App On atabricks </title>
        </head>
        <body>
            <center>
                <p> 
                    <h1> Welcome to FastAPI App on the Databricks Data Intelligence Platform</h1> 
                </p>
            </center>
        </body>
        </html>
    """


@app.get("/api/health", response_class=JSONResponse)
def health_check():
    """ Get App health status and return as JSON."""
    return { "status": "healthy" }


@app.get("/api/warehouses", response_class=JSONResponse)
def list_warehouses():
    """ Fetch warehouses' details using the Databricks SDK and return them as JSON."""

    return [
        {
            "id": wh.id,
            "name": wh.name,
            "state": wh.state.value if wh.state else None,
        }
        for wh in w.warehouses.list()
    ]

