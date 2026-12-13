

import os
from fastapi import FastAPI, HTTPException
from databricks.sdk import WorkspaceClient

app = FastAPI(title="Databricks FastAPI App")

# Automatically authenticates using the Databricks App's Service Principal
w = WorkspaceClient()

@app.get("/")
def read_root():
    return """
        <!DOCTYPE html>
        <html lang='en'><br><br>
            <center>
                <h1> Welcome to FastAPI App on the Databricks Data Intelligence Platform</h1><br><br>
            /center>
        </html>"
    """


@app.get("/api/health")
def health_check():
    return {"status": "healthy"}


@app.get("/api/warehouses")
def list_warehouses():
    """
      Fetch warehouses using the Databricks SDK and return them as JSON.
    """
    return [
        {
            "id": wh.id,
            "name": wh.name,
            "state": wh.state.value if wh.state else None,
        }
        for wh in w.warehouses.list()
    ]



replace main:app with app:app
  
replace /health with /api/health

replace /api/clusters with /api/warehouses
