"""The Ambassador can be posted to a city-state: the city's owner goes in PARAM_PLAYER_ONE."""

from civ_mcp import lua as lq


def test_own_city_by_default():
    code = lq.build_assign_governor("GOVERNOR_THE_AMBASSADOR", 65536)
    assert "local owner = -1" in code
    assert "if owner < 0 then owner = me end" in code
    assert "PARAM_PLAYER_ONE] = owner" in code


def test_city_state_owner():
    code = lq.build_assign_governor("GOVERNOR_THE_AMBASSADOR", 65536, 7)
    assert "local owner = 7" in code
    assert "CityManager.GetCity(owner, 65536 % 65536)" in code
