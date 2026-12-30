"""Use only transient simulated ledgers."""

import pytest

from etude.providers.budget import RUN_CAP, TASK_CAP, BudgetError, Ledger


def test_restarts(tmp_path):
    path = tmp_path / "ledger"
    Ledger.initialize(path)
    first = Ledger(path, "development")
    pending = first.reserve(RUN_CAP)
    with pytest.raises(BudgetError):
        Ledger(path, "development").reserve(1)
    with pytest.raises(BudgetError):
        Ledger(path, "review").settle(pending, 1)
    for i in range(9):
        ledger = Ledger(path, f"review-{i}")
        ticket = ledger.reserve(RUN_CAP)
        ledger.settle(ticket, RUN_CAP)
    last = Ledger(path, "another")
    assert last.balance().task_remaining == 0
    assert last.balance().reserved == RUN_CAP
    assert last.balance().consumed == TASK_CAP - RUN_CAP
    with pytest.raises(BudgetError):
        last.reserve(1)
    first.settle(pending, 1)
    assert last.balance().task_remaining == RUN_CAP - 1
    with pytest.raises(BudgetError):
        first.settle(pending, 1)
    with pytest.raises(FileExistsError):
        Ledger.initialize(path)


@pytest.mark.parametrize("value", [None, 0, -1, True, 0.1, RUN_CAP + 1])
def test_unbounded_or_excess(tmp_path, value):
    path = tmp_path / "ledger"
    Ledger.initialize(path)
    ledger = Ledger(path, "run")
    with pytest.raises(BudgetError):
        ledger.reserve(value)
    assert ledger.balance().task_remaining == TASK_CAP


@pytest.mark.parametrize(
    "data", [None, "", "corrupt\n", "etude-task-002-v1\n[", "etude-task-002-v1\n{}\n"]
)
def test_unknown_prior_spend(tmp_path, data):
    path = tmp_path / "ledger"
    if data is not None:
        path.write_text(data)
    with pytest.raises(BudgetError):
        Ledger(path, "run").reserve(1)
