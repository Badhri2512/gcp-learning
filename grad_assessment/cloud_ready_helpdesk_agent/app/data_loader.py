import json
import os
from typing import List, Dict, Any

def load_json_data(file_path: str) -> List[Dict[str, Any]]:
    """Load JSON data from file"""
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            return json.load(file)
    except FileNotFoundError:
        print(f"File not found: {file_path}")
        return []
    except json.JSONDecodeError:
        print(f"Invalid JSON in: {file_path}")
        return []

def save_json_data(file_path: str, data: List[Dict[str, Any]]) -> bool:
    """Save JSON data to file"""
    try:
        with open(file_path, 'w', encoding='utf-8') as file:
            json.dump(data, file, indent=2)
        return True
    except Exception as e:
        print(f"Error saving data: {e}")
        return False

def append_to_json(file_path: str, new_entry: Dict[str, Any]) -> bool:
    """Append entry to JSON file"""
    existing_data = load_json_data(file_path)
    existing_data.append(new_entry)
    return save_json_data(file_path, existing_data)