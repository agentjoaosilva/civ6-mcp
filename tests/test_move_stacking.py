"""The move pre-check refuses a tile only when a friendly unit of the same formation class is on it:
a support unit (Siege Tower) shares a tile with a combat unit, as the game allows."""
from civ_mcp.lua.units import build_move_unit


def test_stacking_compares_formation_classes():
    lua = build_move_unit(3, 25, 26)
    assert 'otherInfo.FormationClass == myClass' in lua
    assert 'FORMATION_CLASS_CIVILIAN' not in lua


def test_ranged_unit_that_cannot_fire_is_not_sent_into_melee():
    from civ_mcp.lua.units import build_attack_unit
    lua = build_attack_unit(3, 21, 20)
    assert "ERR:CANNOT_FIRE" in lua
    assert lua.index("ERR:CANNOT_FIRE") < lua.index("if isRanged then")
