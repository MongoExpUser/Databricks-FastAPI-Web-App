

import os
from fastapi import FastAPI, HTTPException
from databricks.sdk import WorkspaceClient

app = FastAPI(title="Databricks FastAPI App")

# Automatically authenticates using the Databricks App's Service Principal
w = WorkspaceClient()

@app.get("/")
def read_root():
    return {
        "status": "running",
        "workspace_host": os.getenv("DATABRICKS_HOST", "unknown"),
    }


@app.get("/api/v1/health")
def health_check():
    return {"status": "healthy"}


@app.get("/api/clusters")
def list_clusters():
    """
      Example endpoint using the Databricks SDK.
    """

    try:
        clusters = [
            {"cluster_id": c.cluster_id, "cluster_name": c.cluster_name, "state": str(c.state)}
            for c in w.clusters.list()
        ]
        return {"clusters": clusters}

    except(Exception) as e:
        raise HTTPException(status_code=500, detail=str(e))

  
