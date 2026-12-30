"""Synthetic Responses API fixtures. No provider client or credential required."""

import json
import sys
from dataclasses import asdict
from unittest.mock import Mock

import pytest

from etude.application.tutor import Tutor
from etude.examples import tutor as example
from etude.providers.budget import RUN_CAP, Ledger
from etude.providers.gateway import (
    PROMPT_VERSION,
    SCHEMA_VERSION,
    Failure,
    Gateway,
    Reply,
    Usage,
)
from etude.providers.openai import MODEL, OpenAI
from etude.theory.interval import Pitch, measure

START = Pitch("E", 0, 4)
END = Pitch("G", 1, 4)
CALL = {
    "type": "function_call",
    "id": "fc_1",
    "status": "completed",
    "name": "measure_interval",
    "call_id": "call_secret123",
    "arguments": json.dumps({"start": asdict(START), "end": asdict(END)}),
}
TEXT = {
    "type": "message",
    "role": "assistant",
    "status": "completed",
    "content": [{"type": "output_text", "text": "A major third."}],
}
UNITS = {"input_tokens": 300, "output_tokens": 100}
BOUND = 13_500_000


def wire(*items, **extra):
    return 200, json.dumps(
        {
            "status": "completed",
            "output": items,
            "model": MODEL,
            "usage": UNITS,
            **extra,
        }
    )


@pytest.fixture
def setup(tmp_path):
    path = tmp_path / "synthetic"
    Ledger.initialize(path)
    ledger = Ledger(path, "synthetic")
    fake = Mock()
    gateway = Gateway(OpenAI(fake, ledger), MODEL)
    return Tutor(gateway), fake, ledger


def test_exchange(setup):
    tutor, fake, ledger = setup
    events = iter([wire(CALL), wire(TEXT)])

    def send(payload, timeout):
        assert 0 < timeout <= 30
        assert ledger.balance().reserved == BOUND
        return next(events)

    fake.side_effect = send
    assert tutor.ask("E4 to G♯4?") == Reply("A major third.")
    first, second = [c.args[0] for c in fake.call_args_list]
    assert first["input"] == [{"role": "user", "content": "E4 to G♯4?"}]
    assert first["store"] is first["parallel_tool_calls"] is False
    assert first["model"] == MODEL and first["max_output_tokens"] == 1000
    (tool,) = first["tools"]
    assert tool["strict"] and tool["name"] == "measure_interval"
    params = tool["parameters"]
    assert set(params["required"]) == {"start", "end"}
    assert not params["additionalProperties"]
    assert not params["properties"]["start"]["additionalProperties"]
    call, result = second["input"][-2:]
    assert call["call_id"] == result["call_id"] == CALL["call_id"]
    assert result["type"] == "function_call_output"
    assert json.loads(result["output"]) == asdict(measure(START, END))
    a, b = tutor.gateway.traces
    assert a.call_digest == b.call_digest and a.call_digest
    assert a.adapter == "openai_simulated"
    assert a.requested_model == a.returned_model == MODEL
    assert a.prompt == PROMPT_VERSION and a.schema == SCHEMA_VERSION
    assert a.elapsed_seconds >= 0 and a.usage == Usage(300, 100)
    assert a.estimated_usd_nano == 675000
    assert ledger.balance().consumed == 1350000 and ledger.balance().reserved == 0
    for secret in (CALL["call_id"], "E4", "major third"):
        assert secret not in repr((a, b))


@pytest.mark.parametrize(
    "event,reason",
    [
        (TimeoutError("sensitive"), Failure.TIMEOUT),
        (RuntimeError("Authorization: sensitive"), Failure.ERROR),
        ((429, "sensitive"), Failure.RATE),
        ((500, "sensitive"), Failure.ERROR),
        ((200, "{"), Failure.INVALID),
        (
            wire({**TEXT, "content": [{"type": "refusal", "refusal": "sensitive"}]}),
            Failure.REFUSED,
        ),
        (wire(CALL, TEXT), Failure.INVALID),
        (wire(), Failure.INVALID),
        (wire(CALL, status="incomplete"), Failure.INVALID),
        (wire(CALL, model="sensitive"), Failure.INVALID),
        (wire(CALL, usage={"input_tokens": True, "output_tokens": 3}), Failure.INVALID),
        (wire({**CALL, "arguments": '{"start":1,"start":2}'}), Failure.INVALID),
        (wire({**CALL, "arguments": "{"}), Failure.INVALID),
        (wire({**CALL, "result": "fake"}), Failure.INVALID),
        (wire({**CALL, "name": "solve"}), Failure.FORBIDDEN),
        (wire({"type": "function_call_output", "output": "fake"}), Failure.INVALID),
    ],
)
def test_failures(setup, event, reason, caplog):
    tutor, fake, ledger = setup
    fake.side_effect = [event]
    assert tutor.ask("sensitive") is reason
    fake.assert_called_once()
    assert "sensitive" not in repr(tutor.gateway.traces) + caplog.text
    assert tutor.gateway.traces[0].failure is reason
    if reason in (Failure.TIMEOUT, Failure.ERROR, Failure.RATE):
        assert ledger.balance().reserved == BOUND


def test_unknowns(setup):
    tutor, fake, ledger = setup
    fake.return_value = wire(TEXT, model=None, usage=None)
    assert tutor.ask("question") == Reply("A major third.")
    (trace,) = tutor.gateway.traces
    assert trace.usage is trace.returned_model is trace.estimated_usd_nano is None
    assert ledger.balance().reserved == BOUND


def test_budget_denial_before_send(setup):
    tutor, fake, ledger = setup
    assert tutor.ask("x" * 12000) is Failure.BUDGET
    ledger.reserve(RUN_CAP - BOUND + 1)
    assert tutor.ask("question") is Failure.BUDGET
    fake.assert_not_called()


@pytest.mark.parametrize(
    "credential,reason", [("dummy-do-not-log", Failure.HOLD), ("", Failure.KEY)]
)
def test_live_disabled(monkeypatch, capsys, credential, reason):
    monkeypatch.setenv("OPENAI_API_KEY", credential)
    monkeypatch.setattr(sys, "argv", ["tutor", "--live"])
    run = Mock()
    monkeypatch.setattr(example, "demo", run)
    with pytest.raises(SystemExit) as exc:
        example.main()
    assert exc.value.code == 2
    run.assert_not_called()
    error = capsys.readouterr().err
    assert reason.value in error and "dummy-do-not-log" not in error


def test_default_demo(monkeypatch, capsys):
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    monkeypatch.setattr(sys, "argv", ["tutor"])
    assert example.main() == 0
    out = capsys.readouterr().out
    assert "Offline simulation" in out and out.count("measure_interval") == 2


def test_simulated_multi_turn_transport(setup, capsys):
    tutor, fake, ledger = setup

    def action(cid, end):
        args = {"start": asdict(Pitch("C", 0, 4)), "end": asdict(end)}
        return wire({**CALL, "call_id": cid, "arguments": json.dumps(args)})

    def say(text):
        return wire({**TEXT, "content": [{"type": "output_text", "text": text}]})

    fake.side_effect = [
        action("one", Pitch("F", 1, 4)),
        say("First explanation"),
        action("two", Pitch("G", -1, 4)),
        say("Second explanation"),
        say("Comparison"),
        say("Which notes?"),
    ]
    assert example.demo(tutor.gateway) == 0
    payloads = [c.args[0]["input"] for c in fake.call_args_list]
    assert len(payloads) == 6
    assert payloads[2][0:3] == payloads[1]
    results = [
        json.loads(item["output"])
        for item in payloads[4]
        if item.get("type") == "function_call_output"
    ]
    assert results == [
        asdict(measure(Pitch("C", 0, 4), p))
        for p in (Pitch("F", 1, 4), Pitch("G", -1, 4))
    ]
    assert payloads[5] == [{"role": "user", "content": example.SCENARIOS[1][0]}]
    assert ledger.balance().consumed == 6 * 675000
    assert "Which notes?" in capsys.readouterr().out


def test_import_and_demo_without_network():
    import subprocess

    guard = """
import sys
def audit(event,args):
    # urllib3 checks local IPv6 availability during music21 import.
    if event=="socket.__new__" or (event=="socket.bind" and args[1][0]=="::1"):
        return
    if event.startswith("socket."):
        raise SystemExit(91)
sys.addaudithook(audit)
from etude.examples.tutor import main
raise SystemExit(main())
"""
    result = subprocess.run(
        [sys.executable, "-c", guard],
        capture_output=True,
        env={"PYTHONDONTWRITEBYTECODE": "1"},
        timeout=10,
    )
    assert result.returncode == 0
    assert b"Offline simulation" in result.stdout
