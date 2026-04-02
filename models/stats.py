"""This module defines the Stats data model, which encapsulates the core attributes and derived combat stats for characters in the game. It includes validation to ensure that current HP and mana do not exceed their respective maximums, and provides a structured way to represent character stats that can be influenced by race, level, gear, and buffs."""
from pydantic import BaseModel, Field, field_validator

class Stats(BaseModel):
    # Core attributes
    strength: int = Field(default=0, ge=0, description="Affects physical damage")
    agility: int = Field(default=0, ge=0, description="Affects accuracy and dodge")
    intelligence: int = Field(default=0, ge=0, description="Affects magical damage")
    luck: int = Field(default=0, ge=0, description="Affects criticals and death saves")

    # Derived combat stats (can be computed from core)
    max_hp: int = Field(default=1, ge=1)
    current_hp: int = Field(default=1, ge=0)
    physical_resist: float = Field(default=0.0, ge=0, le=1.0)
    magic_resist: float = Field(default=0.0, ge=0, le=1.0)
    
    # Special racial traits
    hp_regen: int = Field(default=0, ge=0, description="HP recovered per turn")
    lifesteal: float = Field(default=0.0, ge=0, le=1.0, description="% of damage converted to HP")
    crit_chance: float = Field(default=0.0, ge=0, le=1.0)
    crit_multiplier: float = Field(default=2.0, ge=1.0)
    # Optional: mana/energy if needed
    max_mana: int = Field(default=0, ge=0)
    current_mana: int = Field(default=0, ge=0)


    @field_validator('current_hp')
    def current_hp_not_exceed_max(cls, v, info):
        max_hp = info.data.get('max_hp')
        if max_hp is not None and v > max_hp:
            return max_hp
        return v

    @field_validator('current_mana')
    def current_mana_not_exceed_max(cls, v, info):
        max_mana = info.data.get('max_mana')
        if max_mana is not None and v > max_mana:
            return max_mana
        return v
    