"""Single-runner spending ledger in integer billionths of a US dollar."""

import json
import os
from dataclasses import dataclass
from pathlib import Path
from uuid import uuid4

from etude.providers.gateway import Usage

RUN_CAP = 500_000_000
TASK_CAP = 5_000_000_000


class BudgetError(Exception):
    """Stop until spending can be reconciled."""


@dataclass(frozen=True)
class Rates:
    input_nano: int
    output_nano: int

    def estimate(self, usage: Usage) -> int:
        if any(
            type(n) is not int or n <= 0 for n in (self.input_nano, self.output_nano)
        ):
            raise BudgetError
        return (
            self.input_nano * usage.input_tokens
            + self.output_nano * usage.output_tokens
        )


@dataclass(frozen=True)
class Balance:
    consumed: int
    reserved: int
    run_remaining: int
    task_remaining: int


class Ledger:
    """Append and flush before dispatch. Never recreate missing state on open."""

    def __init__(self, path: Path, run: str):
        self.path = path
        self.run = run

    @staticmethod
    def initialize(path: Path) -> None:
        with path.open("x") as stream:
            stream.write("etude-task-002-v1\n")

    def balance(self) -> Balance:
        return self._update(None)

    def reserve(self, bound: int) -> str:
        ticket = uuid4().hex
        self._update(["reserve", self.run, ticket, bound])
        return ticket

    def settle(self, ticket: str, cost: int) -> None:
        self._update(["settle", self.run, ticket, cost])

    def _update(self, event: list[object] | None) -> Balance:
        # A leftover lock after a crash also requires reconciliation.
        lock = self.path.with_name(self.path.name + ".lock")
        try:
            lock.touch(exist_ok=False)
            try:
                with self.path.open("r+") as stream:
                    raw = stream.read()
                    if not raw.endswith("\n"):
                        raise BudgetError
                    header, *lines = raw.splitlines()
                    if header != "etude-task-002-v1":
                        raise BudgetError
                    if event is not None:
                        lines.append(json.dumps(event))
                    balance = self._replay(lines)
                    if event is not None:
                        stream.write(lines[-1] + "\n")
                        stream.flush()
                        os.fsync(stream.fileno())
                    return balance
            finally:
                lock.unlink()
        except (OSError, ValueError, RecursionError):
            raise BudgetError from None

    def _replay(self, lines: list[str]) -> Balance:
        pending: dict[str, tuple[str, int]] = {}
        seen: set[str] = set()
        runs: dict[str, int] = {}
        consumed = reserved = 0
        for line in lines:
            row = json.loads(line)
            if not isinstance(row, list) or len(row) != 4:
                raise BudgetError
            kind, run, ticket, value = row
            if (
                not isinstance(run, str)
                or not run
                or not isinstance(ticket, str)
                or not ticket
                or type(value) is not int
                or value <= 0
            ):
                raise BudgetError
            if kind == "reserve" and ticket not in seen:
                seen.add(ticket)
                pending[ticket] = (run, value)
                reserved += value
                runs[run] = runs.get(run, 0) + value
            elif kind == "settle" and ticket in pending:
                owner, bound = pending.pop(ticket)
                if owner != run or value > bound:
                    raise BudgetError
                consumed += value
                reserved -= bound
                runs[run] -= bound - value
            else:
                raise BudgetError
            if runs[run] > RUN_CAP or consumed + reserved > TASK_CAP:
                raise BudgetError
        return Balance(
            consumed,
            reserved,
            RUN_CAP - runs.get(self.run, 0),
            TASK_CAP - consumed - reserved,
        )
