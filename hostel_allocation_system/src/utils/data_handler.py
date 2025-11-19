import json
import os

def load_data(path):
    if not os.path.exists(path):
        return {}

    with open(path, "r") as f:
        try:
            data = json.load(f)

            # Convert list to dict automatically
            if isinstance(data, list):
                print(f"[WARNING] Converting list to dict in {path}")
                return {}

            return data

        except json.JSONDecodeError:
            return {}

def save_data(path, data):
    with open(path, "w") as f:
        json.dump(data, f, indent=4)
