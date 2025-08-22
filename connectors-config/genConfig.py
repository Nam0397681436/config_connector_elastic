import requests
import yaml
import docker
import sys
import json
path_config = r'd:\ElasticIcomm\connectors-config\config.yml'


def create_connector(connector_id,json_config):
    define_conn = json_config.get("connector", {})
    index_name = define_conn.get("index_name")
    service_type = define_conn.get("service_type", "mssql")

    if index_name is None or connector_id is None or service_type is None:
        return {"error": "connector_id, index_name and service_type are required"}
    try:
        resp = requests.put(
            f"http://localhost:9200/_connector/{connector_id}",
            json=define_conn
        )
        if resp.status_code == 200:
            pass
        else:
            return resp.json()
            sys.exit()
    except Exception as e:
        print(f"Lỗi khi tạo connector: {e}")
        sys.exit()
        return {"error": str(e)}
    
    # Đọc file config.yml sang json để them connector mới
    with open(path_config, "r", encoding="utf-8") as f: 
        yaml_data = yaml.safe_load(f)
    if yaml_data is None:
        yaml_data = {"connectors": [], "elasticsearch": {"api_key": "", "host": "http://es01:9200"}}

    new_connector = {
        "api_key": define_conn.get("api_key", ''),
        "connector_id": connector_id,
        "service_type": service_type
    }
    yaml_data["connectors"].append(new_connector)
    with open(path_config, "w", encoding="utf-8") as f:
        yaml.dump(yaml_data, f, allow_unicode=True)

    return {"status": "success", "message": "Connector created successfully", "connector_id": connector_id}

def create_configuration(connector_id, config):
    conf = config.get("configuration", {})
    try:
        req = requests.put(f"http://localhost:9200/_connector/{connector_id}/_configuration", json=conf)
        if req.status_code == 200:
            return {"status": "success", "message": "Connector configuration created successfully"}
        else:
            return {"status": "error", "message": req.text}
    except Exception as e:
        return {"status": "error", "message": str(e)}

def first_sync(connector_id):
    json_sync={
          "id": connector_id,
          "job_type": "full",
          "trigger_method": "on_demand"
    }
    try:
        req = requests.post(f"http://localhost:9200/_connector/_sync_job", json=json_sync)
        if req.status_code == 200:
            return {"status": "success", "message": "First sync started successfully"}
        else:
            return {"status": "error", "message": req.text}
    except Exception as e:
        return {"status": "error", "message": str(e)}