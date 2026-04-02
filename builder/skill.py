"""This module provides functions to create and build Skill objects interactively or programmatically. The create_skill function prompts the user for input to define a skill's attributes, while build_skill allows for direct construction of a Skill object with specified parameters."""
from typing import Optional
from models.skills import Skill, SkillEffectType

def create_skill() -> Skill:
    """
    Interactive function to create a custom skill by prompting user for inputs.
    Returns a Skill object.
    """
    print("Creating a custom skill...")

    id = input("Enter skill ID: ").strip()
    name = input("Enter skill name: ").strip()
    description = input("Enter skill description: ").strip()

    level_required = int(input("Level required: "))
    skill_points_cost = int(input("Skill points cost: "))
    cooldown = int(input("Cooldown (turns): "))
    mana_cost = int(input("Mana cost: "))

    print("Effect types:", [e.value for e in SkillEffectType])
    effect_type_str = input("Enter effect type: ").strip().lower()
    effect_type = SkillEffectType(effect_type_str)

    base_power = float(input("Base power: "))
    scaling_stat = input("Scaling stat (optional): ").strip() or None
    scaling_factor = float(input("Scaling factor: ") or 0)

    dice_sides = int(input("Dice sides (0 for no dice): "))
    hit_threshold = int(input("Hit threshold: "))

    status_effect = input("Status effect (optional): ").strip() or None
    status_duration = int(input("Status duration: ") or 0)

    skill = Skill(
        id=id,
        name=name,
        description=description,
        level_required=level_required,
        skill_points_cost=skill_points_cost,
        cooldown=cooldown,
        mana_cost=mana_cost,
        effect_type=effect_type,
        base_power=base_power,
        scaling_stat=scaling_stat,
        scaling_factor=scaling_factor,
        dice_sides=dice_sides,
        hit_threshold=hit_threshold,
        status_effect=status_effect,
        status_duration=status_duration
    )

    print(f"Skill '{name}' created successfully!")
    return skill

def build_skill(
    id: str,
    name: str,
    description: str,
    level_required: int,
    skill_points_cost: int,
    cooldown: int = 0,
    mana_cost: int = 0,
    effect_type: SkillEffectType = SkillEffectType.DAMAGE,
    base_power: float = 0,
    scaling_stat: Optional[str]= None,
    scaling_factor: float = 0.0,
    dice_sides: int = 0,
    hit_threshold: int = 0,
    status_effect: Optional[str] = None,
    status_duration: int = 0
) -> Skill:
    """
    Build a skill with specified fields.
    Returns a Skill object.
    """
    return Skill(
        id=id,
        name=name,
        description=description,
        level_required=level_required,
        skill_points_cost=skill_points_cost,
        cooldown=cooldown,
        mana_cost=mana_cost,
        effect_type=effect_type,
        base_power=base_power,
        scaling_stat=scaling_stat,
        scaling_factor=scaling_factor,
        dice_sides=dice_sides,
        hit_threshold=hit_threshold,
        status_effect=status_effect,
        status_duration=status_duration
    )

if __name__ == "__main__":
    create_skill()