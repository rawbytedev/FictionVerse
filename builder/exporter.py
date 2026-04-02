"""This module provides functions to export and import Character, Race, and Skill objects to and from JSON files. It uses the built-in json library for serialization and deserialization."""
import json
from typing import Any

def export_to_json(obj: Any, filename: str):
    """
    Export a Character, Race, or Skill object to a JSON file.
    """
    with open(filename, 'w') as f:
        json.dump(obj.model_dump(), f, indent=4)
    print(f"Exported to {filename}")

def import_from_json(filename: str, model_class):
    """
    Import a Character, Race, or Skill from a JSON file.
    model_class should be Character, Race, or Skill.
    """
    with open(filename, 'r') as f:
        data = json.load(f)
    return model_class(**data)
