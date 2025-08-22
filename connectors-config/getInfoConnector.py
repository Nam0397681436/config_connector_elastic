import requests
import docker
import sys

def getAllConnectors():
    try:
        req = requests.get("http://localhost:9200/_connector")
        if req.status_code == 200:
            return {"status": "success", "data": req.json()}
        else:
            return {"status": "error", "message": req.text}
    except Exception as e:
        return {"status": "error", "message": str(e)}
def getConnector(connector_id: str):
    try:
        req = requests.get(f"http://localhost:9200/_connector/{connector_id}")
        if req.status_code == 200:
            return {"status": "success", "data": req.json()}
        else:
            return {"status": "error", "message": req.text}
    except Exception as e:
        return {"status": "error", "message": str(e)}