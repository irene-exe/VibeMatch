import json
from pathlib import Path

# opens and scrapes the raw data file:
# this gets the project folder path
# NOTE, i should probably change it to be dynamic later
project_dir = Path(__file__).resolve().parent.parent #
raw_path = project_dir / "retrival.json" # gets raw dataset

# parses the raw file, and stores it as a list, where each element/json object is stored as a dictionary

def is_json(file_path):
    def reject_constants(val):
        raise ValueError (f"Invalid JSON Constant: {val}")
    
    try:
        # opens the file_path, so information can be extracted
        with open(file_path, "r", encoding="utf-8", errors="strict") as f:
            file = json.load(f, parse_constant=reject_constants)
        return file
    except (OSError, UnicodeDecodeError, json.JSONDecodeError, ValueError):
        return False

def is_not_blank(label, element):
    if (not (isinstance(element.get(label), str)) or element.get(label) is None or element.get(label).strip() == ""):
        print(f"The field {label} is empty")
        return False
    else:
        return True
        
        

def check_is_asset_path(element):
    image_path = project_dir / "assets" / element["asset_path"]
    if not image_path.is_file():
        print(f"{element['id']} missing image at {element['asset_path']}")
        return False
    else:
        return True

def check_missing_fields(element):
    # id is checked separately, so it's not in the fields here
    required_fields = ["tags", "asset_path", "description", "timestamp"]
    missing_fields = [field for field in required_fields if field not in element]
    return missing_fields

def main():
    parsed_ds = is_json(raw_path)
    if not parsed_ds:
        raise ValueError(f"Invalid JSON file: {raw_path}")
    
    dup_ids = set()
    for element in parsed_ds:
        if ("id" not in element):
            raise ValueError(f"Missing required field 'id' in {element}")
        curr_id = element.get("id")
        
        if (curr_id in dup_ids):
            raise ValueError(f"Duplicate id found: {curr_id}")
        else: 
            dup_ids.add(curr_id)
        
        if ("tags" not in element or "asset_path" not in element or "description" not in element or "timestamp" not in element):
            missing_fields = check_missing_fields(element)
            raise ValueError(f"Missing required field in {curr_id} at {missing_fields}")
        
        if (not is_not_blank("id", element)):
            print(f"{curr_id} is missing an id")
        if (not is_not_blank("description", element)):
            print(f"{curr_id} is missing a description")
        #if (not check_is_asset_path(element)):
        #    print(f"{element} is missing an asset path")
        if (not isinstance(element.get("tags"), list) or not element.get("tags")):
            print(f"{curr_id} is missing tags")
        else:
            for label in element.get("tags"):
                if (not (isinstance(label, str) and label.strip() != "")):
                    print(f"{curr_id} has an empty tag: {label}")
        if (not is_not_blank("timestamp", element)):
            print(f"{curr_id} is missing a timestamp")
    
if __name__ == "__main__":
    main()