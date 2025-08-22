from typing import Union
from fastapi import FastAPI
import json
app = FastAPI()
from flask import config
import yaml
import sys
sys.path.append(r'd:\ElasticIcomm\connectors-config')
import genConfig
import getInfoConnector

@app.get("/")
def read_root():
    return {"Hello": "World"}

jsonConfig ={
    "connector":{
         "name": "mssql-connector-api-01",
         "service_type": "mssql",
         "index_name": "mssql_index_two"
    },
    "configuration":{
        "values": {
            "host": "192.168.5.55",
            "port": 1433,
            "username": "sa",
            "password": "123456",
            "database": "NamCN3",
            "tables": "ChuyenDi,DanhGia",
            "schema": "dbo"
        }
    }
}
@app.get("/getAllConnector/")
def get_All_Connector():
    # gọi api lấy thông tin connector
    return getInfoConnector.getAllConnectors()

@app.get("/connector/{connector_id}")
def get_connector(connector_id: str):
    # gọi api lấy thông tin connector
    return getInfoConnector.getConnector(connector_id)

@app.post("/connector/create-connector/")
def create_connector(connector_id: str,config: dict):
     
     # goi api tao connector
     result_created=genConfig.create_connector(connector_id,config)
     if result_created.get("status") != "success":
         return {result_created}
     
     # goi api tao configuration
     result_configured=genConfig.create_configuration(connector_id,config)
     if result_configured.get("status") != "success":
         return {result_configured}
     
     # goi api bat dau sync
     result_sync=genConfig.first_sync(connector_id)
     if result_sync.get("status") != "success":
         return {result_sync}
     return {"status": "success", "message": "Connector and configuration created successfully and first_sync started successfully"}

      
