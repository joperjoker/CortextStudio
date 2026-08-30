import json
import os

config_path = r"C:\Users\Eugene Teo\.hermes\hermes.json"
with open(config_path, "r") as f:
    data = json.load(f)

def replace_model(obj):
    if isinstance(obj, dict):
        for k, v in obj.items():
            if isinstance(v, str) and "gemma4:e4b" in v:
                obj[k] = v.replace("gemma4:e4b", "phi4-mini")
            else:
                replace_model(v)
    elif isinstance(obj, list):
        for i, item in enumerate(obj):
            if isinstance(item, str) and "gemma4:e4b" in item:
                obj[i] = item.replace("gemma4:e4b", "phi4-mini")
            else:
                replace_model(item)

replace_model(data)

with open(config_path, "w") as f:
    json.dump(data, f, indent=2)

print("Updated hermes.json")
