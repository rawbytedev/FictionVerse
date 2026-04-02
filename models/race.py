"""This module defines the Race data model, which represents a character race in the game. It includes attributes such as base stats, growth rates, and special traits that affect character creation and progression."""
from enum import Enum
from typing import Dict
from pydantic import BaseModel, Field, field_validator
from .stats import Stats

class RaceType(str, Enum):
    HUMAN = "human"
    UNDEAD = "undead"
    VAMPIRE = "vampire"
    ELF = "elf"
    # add race
class Race(BaseModel):
    name: RaceType
    base_stats: Stats  # Stats at level 1
    growth: Dict[str, float] = Field(default_factory=dict)  # Per-level increase for each stat
    special_traits: list[str] = Field(default_factory=list)  # e.g., ["lifesteal", "poison_immunity"]

    @field_validator('growth')
    def validate_growth_keys(cls, v):
        allowed = {"strength", "agility", "intelligence", "luck", "max_hp", "physical_resist", "magic_resist", "hp_regen", "lifesteal", "crit_chance", "crit_multiplier", "max_mana"}
        invalid = set(v).difference(allowed)
        if invalid:
            raise ValueError(f"Invalid growth stats: {invalid}")
        return v


    def apply_growth(self, level: int) -> Stats:
        """Return a copy of base_stats with growth applied for the given level."""
        if level < 1:
            raise ValueError("Level must be at least 1")
        stats = self.base_stats.model_copy()
        for stat_name, increment in self.growth.items():
            if hasattr(stats, stat_name):
                current = getattr(stats, stat_name)
                setattr(stats, stat_name, current + increment * (level - 1))
        return stats