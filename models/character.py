"""This module defines the Character data model, which represents a player character in the game. It includes attributes such as name"""
from pydantic import BaseModel, field_validator, Field, model_validator
from typing import List, Optional, Dict, Union
from models.race import Race, RaceType
from models.race_registry import get_race_by_type
from models.skills import Skill
from .stats import Stats

class Character(BaseModel):
    id: str
    name: str
    race: Race
    level: int = Field(default=1, ge=1)
    total_xp: int = Field(default=0, ge=0)  # cumulative XP earned (for leaderboards)
    current_xp: int = Field(default=0, ge=0)  # XP towards next level
    skill_points: int = Field(default=0, ge=0)
    stats: Stats  # current computed stats (including race, level, gear, buffs)
    base_stats: Stats  # base from race/level
    equipped_items: List[str] = Field(default_factory=list)  # item IDs
    active_buffs: List[Dict] = Field(default_factory=list)  # temporary modifiers
    known_skills: List[str] = Field(default_factory=list)  # skill IDs
    faction_id: Optional[str] = None

    # Optional: divine blessing info
    blessing: Optional[Dict] = None

    @classmethod
    def create(cls, id: str, name: str, race_type: RaceType, **kwargs) -> 'Character':
        """Create a Character using race_type, automatically fetching the Race."""
        race = get_race_by_type(race_type)
        return cls(id=id, name=name, race=race, **kwargs)

    @field_validator('stats', 'base_stats', mode='before')
    def cast_stats(cls, v):
        if isinstance(v, dict):
            return Stats(**v)
        return v

    @field_validator('current_xp')
    def current_xp_bound(cls, v):
        if v < 0:
            raise ValueError('current_xp cannot be negative')
        return v

    @model_validator(mode='after')
    def initialize_stats(self):
        if not self.base_stats or self.base_stats == Stats():
            self.compute_base_stats()
        if not self.stats or self.stats == Stats():
            self.recompute_effective_stats()
        return self

    def __setattr__(self, name, value):
        super().__setattr__(name, value)
        # Auto-recalc stats when relevant fields change
        if name in ('level', 'race', 'equipped_items', 'active_buffs'):
            self._recalc_stats()

    def _recalc_stats(self):
        """Internal method to recompute stats after changes."""
        self.compute_base_stats()
        self.recompute_effective_stats()

    def compute_base_stats(self) -> Stats:
        """Compute base stats from race and level (race growth applies)."""
        if not self.race:
            raise ValueError("Race is required to compute base stats")

        base = self.race.base_stats.model_copy()
        for stat, per_level in self.race.growth.items():
            if hasattr(base, stat):
                current_val = getattr(base, stat)
                growth_val = per_level * (self.level - 1)
                new_val = current_val + growth_val
                # Cast to int for int fields
                if isinstance(current_val, int):
                    new_val = int(new_val)
                setattr(base, stat, new_val)

        base.current_hp = min(base.current_hp, base.max_hp)
        self.base_stats = base
        return base

    def recompute_effective_stats(self, item_mods: Optional[List[Dict[str, Union[int, float]]]] = None,
                                  buffs: Optional[List[Dict[str, Union[int, float]]]] = None) -> Stats:
        """Compute current effective stats from base stats, item mods, and buffs."""
        if self.base_stats is None:
            self.compute_base_stats()

        item_mods = item_mods or []
        buffs = buffs or []

        effective = self.base_stats.model_copy()

        for mod_list in [item_mods, buffs]:
            for mod in mod_list:
                for stat, val in mod.items():
                    if hasattr(effective, stat):
                        current_val = getattr(effective, stat)
                        new_val = current_val + val
                        # Cast to int for int fields
                        if isinstance(current_val, int):
                            new_val = int(new_val)
                        setattr(effective, stat, new_val)

        effective.current_hp = max(0, min(effective.current_hp, effective.max_hp))
        self.stats = effective
        return effective

    def add_xp(self, amount: int, xp_table: List[int]) -> bool:
        """Add XP, then level up through xp_table, and update base/current stats."""
        if amount < 0:
            raise ValueError("XP amount cannot be negative")

        self.total_xp += amount
        self.current_xp += amount
        leveled = False

        while self.level < len(xp_table) and self.current_xp >= xp_table[self.level - 1]:
            self.current_xp -= xp_table[self.level - 1]
            self.level += 1
            self.skill_points += 1
            leveled = True

        # Stats already recalced via __setattr__ if leveled
        return leveled

    def recalc_stats(self, item_mods: Optional[List[Dict[str, Union[int, float]]]] = None,
                     buffs: Optional[List[Dict[str, Union[int, float]]]] = None) -> Stats:
        """Recompute and store both base and current stats."""
        self.compute_base_stats()
        return self.recompute_effective_stats(item_mods=item_mods, buffs=buffs)

    def can_learn_skill(self, skill: Skill) -> bool:
        return self.level >= skill.level_required and self.skill_points >= skill.skill_points_cost and skill.id not in self.known_skills

    def learn_skill(self, skill: Skill) -> bool:
        if self.can_learn_skill(skill):
            self.skill_points -= skill.skill_points_cost
            self.known_skills.append(skill.id)
            return True
        return False
