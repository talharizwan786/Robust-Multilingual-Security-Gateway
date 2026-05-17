import json
from datetime import datetime

def save_log(log_data):

    log_data["timestamp"] = str(datetime.now())

    with open("audit_logs.jsonl", "a") as file:

        file.write(json.dumps(log_data) + "\n")