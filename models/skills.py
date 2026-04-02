"""This module defines the Skill data model, which represents a skill or ability that characters can use in the game. It includes attributes such as name, description, level requirements, and effect definitions that determine how the skill interacts with character stats and combat mechanics."""
from enum import Enum
from pydantic import BaseModel
from typing import Optional

class SkillEffectType(str, Enum):
    DAMAGE = "damage"
    HEAL = "heal"
    BUFF = "buff"
    DEBUFF = "debuff"

class Skill(BaseModel):
    id: str
    name: str
    description: str
    level_required: int
    skill_points_cost: int
    cooldown: int = 0  # turns
    mana_cost: int = 0
    
    # Effect definition (simplified for now)
    effect_type: SkillEffectType
    base_power: float  # e.g., 50 damage
    scaling_stat: Optional[str] = None  # e.g., "strength"
    scaling_factor: float = 0.0  # e.g., 1.5 means adds 1.5 * stat
    
    # For dice-based skills
    dice_sides: int = 0  # if >0, roll dX and add to power
    hit_threshold: int = 0  # minimum dice roll needed to hit
    
    # Optional: status effects
    status_effect: Optional[str] = None
    status_duration: int = 0