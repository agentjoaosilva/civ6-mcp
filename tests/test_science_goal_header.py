"""The science victory header shows the game's own VP goal, not a fixed 50."""

from civ_mcp import lua as lq
from civ_mcp.narrate import narrate_victory_progress


def _player(pid, name, vp, needed):
    return lq.VictoryPlayerProgress(
        player_id=pid, name=name, score=0, science_vp=vp, science_vp_needed=needed, diplomatic_vp=0,
        tourism=0, military_strength=0, techs_researched=0, civics_completed=0, religion_cities=0)


def test_header_uses_game_goal():
    vp = lq.VictoryProgress(players=[_player(0, "Rome", 0, 25), _player(4, "Ottomans", 20, 25)])
    text = narrate_victory_progress(vp)
    assert "25 VP wins" in text
    assert "50 VP" not in text
