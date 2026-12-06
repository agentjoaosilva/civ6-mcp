"""An attack on an enemy city with no unit on its tile must target the city itself."""

from civ_mcp import lua as lq


def test_attack_falls_back_to_the_city_on_the_tile():
    code = lq.build_attack_unit(30, 57, 15)
    unit_scan = code.index("Map.GetUnitsAt(57, 15)")
    city = code.index("CityManager.GetCityAt(57, 15)")
    bail = code.index("NO_ENEMY")
    # The city is looked up only after the unit scan and before giving up.
    assert unit_scan < city < bail
    assert "DefenseTypes.DISTRICT_OUTER" in code
    assert '"CITY "' in code


def test_lua_braces_balance():
    code = lq.build_attack_unit(30, 57, 15)
    assert code.count("{") == code.count("}")


def test_attack_falls_back_to_a_defended_district():
    code = lq.build_attack_unit(30, 70, 24)
    city = code.index("CityManager.GetCityAt(70, 24)")
    district = code.index("CityManager.GetDistrictAt(70, 24)")
    assert city < district < code.index("NO_ENEMY")
    assert '"DISTRICT "' in code
