"""propose_trade accepts only what was offered: a counter-offer asking more of us is reported, not accepted."""

from civ_mcp import lua as lq

_OB = [{"type": "AGREEMENT", "subtype": "OPEN_BORDERS", "amount": 0, "duration": 0}]


def test_working_deal_always_cleared():
    code = lq.build_propose_trade(5, _OB, _OB)
    assert "HasPendingDeal" not in code
    assert code.index("ClearWorkingDeal") < code.index("AddItemOfType")


def test_counter_asking_more_is_not_accepted():
    code = lq.build_propose_trade(5, _OB, _OB)
    # Our own items are recorded before the proposal is sent.
    assert code.index("offered[sig(item)] = true") < code.index("DealProposalAction.PROPOSED")
    # The ACCEPTED send sits in the branch where the AI asks nothing beyond our offer.
    check = code.index("not offered[sig(item)]")
    countered = code.index('result = "COUNTERED"')
    accept = code.index("DealProposalAction.ACCEPTED")
    assert check < countered < accept
