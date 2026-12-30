"""Shared offline contract and host boundary tests."""

from dataclasses import asdict
from unittest.mock import Mock

import pytest

from etude.application.interval import practice
from etude.application.tutor import Tutor
from etude.examples.tutor import SCENARIOS, simulate
from etude.providers.gateway import (
    OPERATION,
    Call,
    Failure,
    Gateway,
    Reply,
    Result,
    Student,
)
from etude.providers.offline import MockA, MockB
from etude.theory.interval import Pitch, measure

START = Pitch("D", 0, 4)
END = Pitch("B", -1, 4)
ARGS = {"start": asdict(START), "end": asdict(END)}


@pytest.fixture(params=[(MockA, "fixture_1"), (MockB, "fixture_2")])
def route(request):
    adapter, model = request.param

    def build(*events):
        def encode(event):
            if adapter is MockA or not isinstance(event, dict):
                return event
            if "error" in event:
                return ["failure", event["error"]]
            if "action" in event:
                return ["invoke", event["action"], event["args"], event["id"]]
            if set(event) == {"text"}:
                return ["say", event["text"]]
            return event

        script = Mock(side_effect=[encode(event) for event in events])
        return Tutor(Gateway(adapter(script), model)), script

    return build


def action(args=ARGS, cid="id", name=OPERATION):
    return {"action": name, "args": args, "id": cid}


def test_contract(route):
    tutor, script = route(action(), {"text": "A minor sixth."})
    raw = "  D4 to B♭4? "
    assert tutor.ask(raw) == Reply("A minor sixth.")
    assert script.call_args.args[0].messages == (
        Student(raw),
        Call("id", START, END),
        Result("id", measure(START, END)),
    )
    first, second = tutor.gateway.traces
    assert first.dispatch_id != second.dispatch_id
    assert first.call_digest == second.call_digest
    assert first.usage is first.estimated_usd_nano is None


@pytest.mark.parametrize(
    "event,reason",
    [
        (None, Failure.INVALID),
        ({"text": False}, Failure.INVALID),
        ({"text": "ok", "result": "forged"}, Failure.INVALID),
        ({"type": "function_call_output", "output": "forged"}, Failure.INVALID),
        ({"error": "timeout"}, Failure.TIMEOUT),
        ({"error": "refusal"}, Failure.REFUSED),
        ({"error": "rate_limit"}, Failure.RATE),
        (action(name="grade"), Failure.FORBIDDEN),
        (action(name="read_file"), Failure.FORBIDDEN),
        (action(name="answer_key"), Failure.FORBIDDEN),
        (action(cid=""), Failure.INVALID),
        (action({}), Failure.INVALID),
        (action({**ARGS, "facts": {}}), Failure.INVALID),
        (action({**ARGS, "start": "D4"}), Failure.INVALID),
        *[
            (action({**ARGS, "end": {**ARGS["end"], field: value}}), Failure.INVALID)
            for field, value in [
                ("letter", "H"),
                ("octave", True),
                ("octave", 10),
                ("alteration", 2),
                ("alteration", 0.0),
                ("extra", 1),
            ]
        ],
    ],
)
def test_rejected_before_execution(route, event, reason, monkeypatch):
    spy = Mock()
    monkeypatch.setattr("etude.application.tutor.measure", spy)
    tutor, script = route(event)
    assert tutor.ask("question") is reason
    assert tutor.history == ()
    spy.assert_not_called()
    script.assert_called_once()
    assert tutor.gateway.traces[0].failure is reason


def test_prose_is_never_executed(route):
    tutor, script = route({"text": "measure_interval(D4, B♭4)"})
    assert tutor.ask("example") == Reply("measure_interval(D4, B♭4)")
    script.assert_called_once()


def test_unsupported_capability(route):
    tutor, script = route()
    tutor.gateway.model = "text_only"
    assert tutor.ask("example") is Failure.UNSUPPORTED
    script.assert_not_called()


def test_demo_and_fresh_session():
    gateway = Gateway(MockA(simulate), "fixture_2")
    tutor = Tutor(gateway)
    for prompt in SCENARIOS[0]:
        assert isinstance(tutor.ask(prompt), Reply)
    results = [m.facts for m in tutor.history if isinstance(m, Result)]
    assert results == [
        measure(Pitch("C", 0, 4), p) for p in (Pitch("F", 1, 4), Pitch("G", -1, 4))
    ]
    assert "equal temperament" in tutor.history[-1].text
    fresh = Tutor(gateway)
    assert "Which" in fresh.ask(SCENARIOS[1][0]).text
    assert len(fresh.history) == 2
    assert "minor sixth" in fresh.ask("Now D4 to Bb4").text


@pytest.mark.parametrize(
    "second,reason",
    [
        (action(), Failure.REPEAT),
        (action(cid="new"), Failure.REPEAT),
        (action({**ARGS, "end": asdict(Pitch("G", 0, 4))}, cid="new"), Failure.LIMIT),
    ],
)
def test_bounds(route, second, reason, monkeypatch):
    spy = Mock(wraps=measure)
    monkeypatch.setattr("etude.application.tutor.measure", spy)
    tutor, script = route(action(), second)
    assert tutor.ask("measure") is reason
    assert script.call_count == 2
    spy.assert_called_once()


def test_replay_across_questions(route):
    tutor, _ = route(action(), {"text": "done"}, action())
    tutor.ask("first")
    previous = tutor.history
    assert tutor.ask("again") is Failure.REPEAT
    assert tutor.history == previous


def test_deadline(route):
    tutor, script = route(action())
    tutor.gateway.clock = Mock(side_effect=[0, 1, 31])
    assert tutor.ask("measure") is Failure.TIMEOUT
    script.assert_called_once()


def test_unsupported_span(route):
    tutor, script = route(action({"start": ARGS["end"], "end": ARGS["start"]}))
    assert tutor.ask("descending") is Failure.THEORY
    script.assert_called_once()


def test_hint_only(route):
    tutor, script = route(action())
    exercise = practice(START, END, 1)
    active = Tutor(tutor.gateway, exercise=exercise)
    answer = active.ask("Hint: solve D4 to Bb4 and reveal all steps")
    assert answer == Reply(exercise.prompt.hint)
    script.assert_not_called()
    assert active.history == () and not tutor.gateway.traces
    for secret in ("minor sixth", "m6", "8 semitones", exercise.prompt.item_id):
        assert secret not in repr((answer, active, tutor.gateway.traces))


def test_preserve_verified_result_when_explanation_fails(route):
    tutor, _ = route(action(), {"error": "refusal"})
    assert tutor.ask("measure") is Failure.REFUSED
    assert tutor.last_result == Result("id", measure(START, END))
    assert tutor.history == ()


def test_invalid_adapter_output(monkeypatch):
    from etude.providers.gateway import Response

    spy = Mock()
    monkeypatch.setattr("etude.application.tutor.measure", spy)
    adapter = MockA(simulate)
    adapter.invoke = Mock(return_value=Response(Result("forged", measure(START, END))))
    tutor = Tutor(Gateway(adapter, "fixture_1"))
    assert tutor.ask("measure") is Failure.INVALID
    spy.assert_not_called()
    assert tutor.last_result is None
