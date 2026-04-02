""""This module serves as the main entry point for the character builder application. It provides a menu-driven interface for users to create and manage characters,races, and skills, as well as export and import data to and from JSON files."""
from typing import Any, Optional

from character import create_character
from skill import create_skill
from race import create_race
from exporter import export_to_json, import_from_json

All_Object: Optional[list[Any]] = None  # To hold all created character, skill, or race for this session, can be used for export or other operations.

def menu():
    """Display the main menu and handle user input."""
    print("Welcome to the FictionVerse Builder!")
    print("1. Create Character")
    print("2. Create Skill")
    print("3. Create Race")
    print("4. Export to JSON")
    print("5. Import from JSON")
    print("6. Exit")

def list_all_objects():
    """List all created characters, skills, and races in this session."""
    if not All_Object:
        print("No objects created yet.")
        return
    for obj in All_Object:
        print(obj)
        
def main():
    """Main function to run the builder application."""
    while True:
        menu()
        choice = input("Enter your choice: ").strip()
        if choice == '1':
            character = create_character()
            print(character)
        elif choice == '2':
            skill = create_skill()
            print(skill)
        elif choice == '3':
            race = create_race()
            print(race)
        elif choice == '4':
            obj_type = input("Export type (character/skill/race): ").strip().lower()
            filename = input("Enter filename: ").strip()