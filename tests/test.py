from models.race import Race, RaceType
from models.stats import Stats
from models.skills import Skill, SkillEffectType
from models import Character
#from data.xp_table import XP_TABLE
XP_TABLE = [100, 200, 300]
def build_undead_race() -> Race:
    return Race(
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
    )

# 1. Define races (simplified)
races = {
    RaceType.UNDEAD: Race(
        name=RaceType.UNDEAD,
        base_stats=Stats(
            strength=8, agility=6, intelligence=4, luck=5,
            max_hp=120, current_hp=120,
            physical_resist=0.1, magic_resist=0.05,
            crit_chance=0.02, hp_regen=5, lifesteal=0
        ),
        growth={
            "strength": 2,
            "agility": 1,
            "intelligence": 1,
            "luck": 1,
            "max_hp": 15,
            "physical_resist": 0.02,
        },
        special_traits=["poison_immune"]
    )
}

# 2. Define a skill
skills = {
    "slash": Skill(
        id="slash",
        name="Slash",
        description="A powerful slash",
        level_required=2,
        skill_points_cost=1,
        effect_type=SkillEffectType.DAMAGE,
        base_power=20,
        scaling_stat="strength",
        scaling_factor=1.2,
        dice_sides=20,
        hit_threshold=8
    )
}

# 3. Create a character
race = build_undead_race()
char = Character(id="p1", name="Undead", race=race, stats=Stats(), base_stats=Stats())

# 4. Initialize stats using race
char.base_stats = char.compute_base_stats()
char.stats = char.recompute_effective_stats()  # no items yet

print(f"Level {char.level} {char.name}")
print(f"Stats: {char.stats.model_dump()}")

# 5. Add XP to level up
char.add_xp(150, XP_TABLE)  # enough to reach level 2
print(f"After XP: Level {char.level}, Skill points: {char.skill_points}")

# 6. Recompute stats after level up
char.base_stats = char.compute_base_stats()
char.stats = char.recompute_effective_stats()
print(f"New stats: {char.stats.model_dump()}")

# 7. Learn a skill
skill = skills["slash"]
if char.learn_skill(skill):
    print(f"Learned {skill.name}")
else:
    print(f"Failed to learn {skill.name}")

print(f"Known skills: {char.known_skills}")