"""This module provides functions to create and build race data interactively or programmatically"""
from models.stats import Stats
from typing import Dict, Any, Optional

def create_race() -> Dict[str, Any]:
    """
    Interactive function to create a custom race by prompting user for inputs.
    Returns a dict representing the race data.
    To integrate, add to RACE_REGISTRY in models/race_registry.py and add to RaceType enum in models/race.py
    """
    print("Creating a custom race...")

    name = input("Enter race name: ").strip()

    print("Enter base stats:")
    strength = int(input("Strength: "))
    agility = int(input("Agility: "))
    intelligence = int(input("Intelligence: "))
    luck = int(input("Luck: "))
    max_hp = int(input("Max HP: "))
    current_hp = max_hp  # Assume full
    physical_resist = float(input("Physical Resist (0-1): "))
    magic_resist = float(input("Magic Resist (0-1): "))
    hp_regen = int(input("HP Regen: "))
    lifesteal = float(input("Lifesteal (0-1): "))
    crit_chance = float(input("Crit Chance (0-1): "))
    crit_multiplier = float(input("Crit Multiplier: "))
    max_mana = int(input("Max Mana: "))
    current_mana = max_mana  # Assume full

    base_stats = Stats(
        strength=strength,
        agility=agility,
        intelligence=intelligence,
        luck=luck,
        max_hp=max_hp,
        current_hp=current_hp,
        physical_resist=physical_resist,
        magic_resist=magic_resist,
        hp_regen=hp_regen,
        lifesteal=lifesteal,
        crit_chance=crit_chance,
        crit_multiplier=crit_multiplier,
        max_mana=max_mana,
        current_mana=current_mana
    )

    print("Enter growth stats (per level, default 0):")
    growth = {}
    growth_stats = ["strength", "agility", "intelligence", "luck", "max_hp", "physical_resist", "magic_resist", "hp_regen", "lifesteal", "crit_chance", "crit_multiplier", "max_mana"]
    for stat in growth_stats:
        val = input(f"{stat}: ").strip()
        if val:
            growth[stat] = float(val)

    traits_input = input("Enter special traits (comma separated, optional): ").strip()
    special_traits = [t.strip() for t in traits_input.split(',') if t.strip()]

    race_data = {
        "name": name,
        "base_stats": base_stats.model_dump(),
        "growth": growth,
        "special_traits": special_traits
    }

    print(f"Custom race '{name}' data created!")
    print("To use this race, add it to models/race_registry.py RACE_REGISTRY and to RaceType enum in models/race.py")
    return race_data

def build_race(
    name: str,
    base_stats: Stats,
    growth: Optional[dict] = None,
    special_traits: Optional[list[str]] = None
) -> Dict[str, Any]:
    """
    Build a race dict with specified fields.
    To create a Race object, integrate into the models.
    """
    return {
        "name": name,
        "base_stats": base_stats.model_dump(),
        "growth": growth or {},
        "special_traits": special_traits or []
    }

if __name__ == "__main__":
    create_race()