"""A leader screen left over after an answered deal must be closed, never a live session."""

from civ_mcp import lua as lq


def test_stale_view_keeps_open_and_queued_sessions():
    code = lq.build_dismiss_stale_view()
    keep = code.index("VIEW_KEPT")
    close = code.index("NaturalWonderPopup_Shown")
    # Both session checks run before the branch that closes the view.
    assert code.index("FindOpenSessionID") < keep < close
    assert code.index("HasQueuedSession") < keep
    # It closes the view only; it never closes a session.
    assert "CloseSession" not in code
    assert "AddResponse" not in code
