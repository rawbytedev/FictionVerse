"""This module serves as the main entry point for the character builder application. It provides a menu-driven interface for users to create and manage characters, races, and skills, as well as export and import data to and from JSON files."""
from typing import Any, List
from models.character import Character as CharacterModel
from models.skills import Skill as SkillModel
from models.race import Race as RaceModel
from .character import create_character
from .skill import create_skill
from .race import create_race
from .exporter import export_to_json, import_from_json

# Session caches
session_characters: List[Any] = []
session_skills: List[Any] = []
session_races: List[Any] = []


def menu():
    """Display the main menu and handle user input."""
    print("\n=== FictionVerse Builder ===")
    print("1. Create Character")
    print("2. Create Skill")
    print("3. Create Race")
    print("4. List Objects")
    print("5. Export Objects")
    print("6. Import Object")
    print("7. Exit")


def object_summary(obj: Any) -> str:
    """Return a short summary for an object."""
    id_value = getattr(obj, 'id', None)
    name_value = getattr(obj, 'name', None)
    typ = obj.__class__.__name__
    return f"[{typ}] id={id_value!r}, name={name_value!r}"


def add_to_session(obj: Any):
    """Add created object to the proper session list."""


    if isinstance(obj, CharacterModel):
        session_characters.append(obj)
    elif isinstance(obj, SkillModel):
        session_skills.append(obj)
    elif isinstance(obj, RaceModel):
        session_races.append(obj)


def list_objects():
    """List all objects in session (summary + optional detail)."""
    total = len(session_characters) + len(session_skills) + len(session_races)
    if total == 0:
        print("No objects created yet.")
        return

    print(f"\nSession summary: {total} objects")
    print(f"- Characters: {len(session_characters)}")
    print(f"- Skills: {len(session_skills)}")
    print(f"- Races: {len(session_races)}")

    print("\nSummary listing:")
    for obj in session_characters + session_skills + session_races:
        print(object_summary(obj))

    detail = input("Show full detail for all objects? (y/N): ").strip().lower()
    if detail == 'y':
        print("\n=== Full object detail ===")
        for obj in session_characters + session_skills + session_races:
            dump = obj.model_dump() if hasattr(obj, 'model_dump') else obj.__dict__
            print(obj.__class__.__name__, dump)


def upload_object_via_import():
    """Import a single object from JSON file and store in session by selection type."""
    object_type = input("Object type to import (character/skill/race): ").strip().lower()
    filename = input("JSON file path: ").strip()
    if not filename:
        print("File path is required.")
        return

    if object_type not in ('character', 'skill', 'race'):
        print("Invalid object type.")
        return

    model_class = {
        'character': __import__('models.character', fromlist=['Character']).Character,
        'skill': __import__('models.skills', fromlist=['Skill']).Skill,
        'race': __import__('models.race', fromlist=['Race']).Race,
    }[object_type]

    obj = import_from_json(filename, model_class)
    add_to_session(obj)
    print(f"Imported {object_type} and added to session: {object_summary(obj)}")


def export_one_object():
    """Export specific object by type and index to JSON."""
    object_type = input("Select type to export (character/skill/race): ").strip().lower()
    if object_type == 'character':
        pool = session_characters
    elif object_type == 'skill':
        pool = session_skills
    elif object_type == 'race':
        pool = session_races
    else:
        print("Invalid type")
        return

    if not pool:
        print(f"No {object_type}s available in this session.")
        return

    for idx, obj in enumerate(pool, start=1):
        print(f"{idx}. {object_summary(obj)}")

    index_str = input("Enter item number to export: ").strip()
    if not index_str.isdigit() or not (1 <= int(index_str) <= len(pool)):
        print("Invalid selection")
        return

    item = pool[int(index_str) - 1]
    filename = input("Enter export filename: ").strip()
    if not filename:
        print("Filename is required")
        return

    export_to_json(item, filename)


def export_group():
    """Export a group (characters/skills/races) to a single JSON file."""
    object_type = input("Select group (character/skill/race): ").strip().lower()
    if object_type == 'character':
        pool = session_characters
    elif object_type == 'skill':
        pool = session_skills
    elif object_type == 'race':
        pool = session_races
    else:
        print("Invalid group")
        return

    if not pool:
        print(f"No objects in group {object_type}")
        return

    filename = input("Enter export filename: ").strip()
    if not filename:
        print("Filename is required")
        return

    # Create simple list dicts for export
    data = [obj.model_dump() if hasattr(obj, 'model_dump') else obj.__dict__ for obj in pool]
    with open(filename, 'w', encoding='utf-8') as f:
        import json
        json.dump(data, f, ensure_ascii=False, indent=4)

    print(f"Exported {len(pool)} {object_type}(s) to {filename}")


def export_all_objects():
    """Export all created objects to one JSON file."""
    if not (session_characters or session_skills or session_races):
        print("No objects to export.")
        return

    filename = input("Enter export filename for all objects: ").strip()
    if not filename:
        print("Filename is required")
        return

    data = {
        'characters': [c.model_dump() for c in session_characters],
        'skills': [s.model_dump() for s in session_skills],
        'races': [r.model_dump() for r in session_races],
    }

    with open(filename, 'w', encoding='utf-8') as f:
        import json
        json.dump(data, f, ensure_ascii=False, indent=4)

    print(f"Exported all objects to {filename}")


def export_menu():
    """Submenu for exporting options."""
    while True:
        print("\nExport menu:")
        print("1. Export single object")
        print("2. Export group")
        print("3. Export all")
        print("4. Back")

        choice = input("Choose export option: ").strip()
        if choice == '1':
            export_one_object()
        elif choice == '2':
            export_group()
        elif choice == '3':
            export_all_objects()
        elif choice == '4':
            return
        else:
            print("Invalid option, try again.")


def main():
    """Main function to run the builder application."""
    while True:
        menu()
        choice = input("Enter your choice: ").strip()

        if choice == '1':
            char = create_character()
            add_to_session(char)
            print(object_summary(char))

        elif choice == '2':
            skl = create_skill()
            add_to_session(skl)
            print(object_summary(skl))

        elif choice == '3':
            rc = create_race()
            add_to_session(rc)
            print(object_summary(rc))

        elif choice == '4':
            list_objects()

        elif choice == '5':
            export_menu()

        elif choice == '6':
            upload_object_via_import()

        elif choice == '7':
            print("Exiting FictionVerse Builder. Bye!")
            break

        else:
            print("Unknown choice. Please select a number from 1 to 7.")
