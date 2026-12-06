"""get_cities shows the "flips in N turns" countdown only while a city's loyalty falls.

The game's turns-to-conversion also counts while loyalty rises: a captured city
gaining 13.7 loyalty a turn read "flips in 31 turns".
"""

from civ_mcp import lua as lq
from civ_mcp.narrate import narrate_cities


def _city(per_turn, flip):
    return lq.CityInfo(
        city_id=1, name="Palmyra", x=10, y=12, population=8, food=10, production=12, gold=4,
        science=3, culture=2, faith=1, housing=10, amenities=1, turns_to_grow=5, food_surplus=2.0,
        loyalty=48.0, loyalty_per_turn=per_turn, turns_to_loyalty_flip=flip)


def test_falling_city_shows_countdown():
    assert "!! Loyalty: 48/100 (-5.0/turn, flips in 8 turns)" in narrate_cities([_city(-5.0, 8)])


def test_rising_city_shows_no_countdown():
    text = narrate_cities([_city(13.7, 31)])
    assert "!! Loyalty: 48/100 (+13.7/turn)" in text
    assert "flips in" not in text


def test_steady_city_shows_no_countdown():
    text = narrate_cities([_city(0.0, 12)])
    assert "!! Loyalty: 48/100 (+0.0/turn)" in text
    assert "flips in" not in text
