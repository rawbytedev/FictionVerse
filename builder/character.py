"""
This module provides functions to create and build Character objects interactively or programmatically.
The create_character function prompts the user for input to define a character's attributes, while build_character allows for direct construction of a Character object with specified parameters.
"""
from models.character import Character
from models.race import RaceType
from models.stats import Stats
from models.race_registry import get_race_by_type
from typing import List, Optional, Dict

def create_character() -> Character:
    """
    Interactive function to create a character by prompting user for inputs.
    Returns a fully initialized Character object.
    """
    print("Creating a new character...")

    # Get basic info
    id = input("Enter character ID: ").strip()
    name = input("Enter character name: ").strip()

    # Get race
    valid_races = [rt.value for rt in RaceType]
    print(f"Available races: {', '.join(valid_races)}")
    race_input = input("Enter race type: ").strip().lower()
    while race_input not in valid_races:
        print(f"Invalid race. Available: {', '.join(valid_races)}")
        race_input = input("Enter race type: ").strip().lower()
    race_type = RaceType(race_input)

    # Optional: level
    level_input = input("Enter level (default 1): ").strip()
    level = int(level_input) if level_input else 1

    # Optional: skill points
    sp_input = input("Enter skill points (default 0): ").strip()
    skill_points = int(sp_input) if sp_input else 0

    # Create character
    character = Character.create(
        id=id,
        name=name,
        race_type=race_type,
        level=level,
        skill_points=skill_points
    )

    print(f"Character '{name}' created successfully!")
    return character

def build_character(
    id: str,
    name: str,
    race_type: RaceType,
    level: int = 1,
    total_xp: int = 0,
    current_xp: int = 0,
    skill_points: int = 0,
    base_stats: Optional[Stats] = None,
    stats: Optional[Stats] = None,
    equipped_items: Optional[List[str]] = None,
    active_buffs: Optional[List[Dict]] = None,
    known_skills: Optional[List[str]] = None,
    faction_id: Optional[str] = None,
    blessing: Optional[Dict] = None
) -> Character:
    """
    Build a character with all specified fields.
    Returns a fully initialized Character object.
    """
    character = Character.create(
        id=id,
        name=name,
        race_type=race_type,
        level=level,
        total_xp=total_xp,
        current_xp=current_xp,
        skill_points=skill_points,
        base_stats=base_stats,
        stats=stats,
        equipped_items=equipped_items or [],
        active_buffs=active_buffs or [],
        known_skills=known_skills or [],
        faction_id=faction_id,
        blessing=blessing
    )
    return character

if __name__ == "__main__":
    create_character()