"""This module defines the RaceRegistry, which is a centralized mapping of RaceType"""
from enum import Enum
from typing import Dict
from .race import Race, RaceType
from .stats import Stats


# Race registry: maps RaceType to Race instances with base stats
RACE_REGISTRY: Dict[RaceType, Race] = {
    RaceType.UNDEAD: Race(
        name=RaceType.UNDEAD,
        base_stats=Stats(
            strength=8,
            agility=6,
            intelligence=4,
            luck=5,
            max_hp=120,
            current_hp=120,
            physical_resist=0.1,
            magic_resist=0.05,
            hp_regen=5,
            lifesteal=0.0,
            crit_chance=0.02,
        ),
        growth={
            "strength": 2,
            "agility": 1,
            "intelligence": 1,
            "luck": 1,
            "max_hp": 15,
            "physical_resist": 0.02,
        },
        special_traits=["poison_immune"],
    ),
    RaceType.HUMAN: Race(
        name=RaceType.HUMAN,
        base_stats=Stats(
            strength=10,
            agility=10,
            intelligence=10,
            luck=10,
            max_hp=100,
            current_hp=100,
            physical_resist=0.0,
            magic_resist=0.0,
            hp_regen=0,
            lifesteal=0.0,
            crit_chance=0.05,
        ),
        growth={
            "strength": 1,
            "agility": 1,
            "intelligence": 1,
            "luck": 1,
            "max_hp": 10,
        },
        special_traits=[],
    ),
    RaceType.ELF: Race(
        name=RaceType.ELF,
        base_stats=Stats(
            strength=6,
            agility=12,
            intelligence=10,
            luck=7,
            max_hp=100,
            current_hp=100,
            physical_resist=0.0,
            magic_resist=0.1,
            hp_regen=3,
            lifesteal=0.0,
            crit_chance=0.03,
        ),
        growth={
            "strength": 1,
            "agility": 2,
            "intelligence": 2,
            "luck": 1,
            "max_hp": 10,
            "magic_resist": 0.02,
        },
        special_traits=["night_vision"],
    ),
    RaceType.VAMPIRE: Race(
        name=RaceType.VAMPIRE,
        base_stats=Stats(
            strength=10,
            agility=8,
            intelligence=6,
            luck=6,
            max_hp=110,
            current_hp=110,
            physical_resist=0.05,
            magic_resist=0.05,
            hp_regen=2,
            lifesteal=0.05,
            crit_chance=0.025,
        ),
        growth={
            "strength": 2,
            "agility": 1,
            "intelligence": 1,
            "luck": 1,
            "max_hp": 12,
            "lifesteal": 0.01,
        },
        special_traits=["lifesteal", "weak_to_sunlight"],
    ),
}

def get_race_by_type(race_type: RaceType) -> Race:
    """Get a Race instance by RaceType."""
    if race_type not in RACE_REGISTRY:
        raise ValueError(f"Race {race_type} not found in registry")
    return RACE_REGISTRY[race_type]