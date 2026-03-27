import pytest

from models.character import Character
from models.race import Race, RaceType
from models.stats import Stats
from models.skills import Skill, SkillEffectType
from models.race_registry import get_race_by_type


def test_base_stats_derive_from_race_and_level():
    char = Character.create(id="p1", name="Undead", race_type=RaceType.UNDEAD, stats=Stats(), base_stats=Stats())

    base_stats = char.compute_base_stats()
    assert base_stats.strength == 8
    assert base_stats.max_hp == 120
    assert base_stats.current_hp == 120

    # Level up and recompute
    char.level = 3
    base_stats2 = char.compute_base_stats()
    assert base_stats2.strength == 8 + 2 * 2
    assert base_stats2.max_hp == 120 + 15 * 2


def test_effective_stats_apply_items_and_buffs():
    char = Character.create(id="p2", name="Undead", race_type=RaceType.UNDEAD, stats=Stats(), base_stats=Stats())
    char.compute_base_stats()

    effective = char.recompute_effective_stats(
        item_mods=[{"strength": 3, "max_hp": 20}],
        buffs=[{"strength": 2, "current_hp": 10}],
    )

    assert effective.strength == 13  # 8 + 3 + 2
    assert effective.max_hp == 140  # 120 + 20
    assert effective.current_hp == 130  # min(120 + 10, 140)


def test_add_xp_levels_and_recalc_stats():
    char = Character.create(id="p3", name="Undead", race_type=RaceType.UNDEAD, stats=Stats(), base_stats=Stats())
    char.compute_base_stats()
    char.recompute_effective_stats()

    xp_table = [100, 200, 300]
    leveled = char.add_xp(150, xp_table)
    assert leveled is True
    assert char.level == 2
    assert char.skill_points == 1
    assert char.current_xp == 50


def test_skill_learning_restrictions():
    char = Character.create(id="p4", name="Undead", race_type=RaceType.UNDEAD, stats=Stats(), base_stats=Stats())
    skill = Skill(
        id="slash",
        name="Slash",
        description="A powerful slash",
        level_required=2,
        skill_points_cost=1,
        effect_type=SkillEffectType.DAMAGE,
        base_power=20,
        dice_sides=20,
        hit_threshold=8,
    )

    char.level = 2
    char.skill_points = 1
    assert char.can_learn_skill(skill)
    assert char.learn_skill(skill) is True
    assert "slash" in char.known_skills

    # can't learn again
    assert char.learn_skill(skill) is False
    assert char.skill_points == 0


def test_validation_for_negative_xp():
    char = Character.create(id="p5", name="Undead", race_type=RaceType.UNDEAD, stats=Stats(), base_stats=Stats())
    with pytest.raises(ValueError):
        char.add_xp(-10, [100])


def test_auto_recalc_on_level_change():
    char = Character.create(id="p6", name="Undead", race_type=RaceType.UNDEAD, stats=Stats(), base_stats=Stats())
    initial_strength = char.stats.strength
    char.level = 2
    assert char.stats.strength > initial_strength  # Should have recalced
    assert isinstance(char.stats.strength, int)  # Ensure type preserved
