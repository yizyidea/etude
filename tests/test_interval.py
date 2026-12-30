from dataclasses import FrozenInstanceError, asdict, replace

import pytest

from etude.application.interval import (
    Mark,
    Status,
    Submission,
    explain,
    grade,
    practice,
)
from etude.examples.interval import main
from etude.theory.interval import IntervalError, Label, Pitch, measure

C4 = Pitch("C", 0, 4)
GB4 = Pitch("G", -1, 4)


@pytest.mark.parametrize(
    "start,end,letters,semitones,quality,name",
    [
        (C4, Pitch("F", 1, 4), 4, 6, "A", "augmented fourth"),
        (C4, GB4, 5, 6, "d", "diminished fifth"),
        (C4, Pitch("E", 0, 4), 3, 4, "M", "major third"),
        (C4, Pitch("E", -1, 4), 3, 3, "m", "minor third"),
        (Pitch("B", 0, 3), C4, 2, 1, "m", "minor second"),
        (C4, Pitch("C", 0, 5), 8, 12, "P", "perfect octave"),
        (C4, Pitch("C", 1, 4), 1, 1, "A", "augmented unison"),
        (Pitch("B", 1, 3), Pitch("C", 1, 4), 2, 1, "m", "minor second"),
        (Pitch("B", -1, 3), Pitch("D", 0, 4), 3, 4, "M", "major third"),
        (C4, Pitch("C", -1, 5), 8, 11, "d", "diminished octave"),
        (C4, Pitch("C", 1, 5), 8, 13, "A", "augmented octave"),
    ],
)
def test_shared_facts(start, end, letters, semitones, quality, name):
    facts = measure(start, end)
    assert (facts.start, facts.end, facts.direction) == (start, end, "ascending")
    assert (facts.letter_count, facts.semitones) == (letters, semitones)
    assert facts.label == Label(quality, letters)
    text = explain(facts)
    assert f"{start} to {end}" in text
    positions = "position" if letters == 1 else "positions"
    assert f"{letters} letter {positions} and {semitones} semitone" in text
    assert f"{name} ({quality}{letters})" in text
    item = practice(start, end, 2)
    assert item.worked_solution() == text
    raw = f" {quality} {letters} "
    result = grade(item, Submission(item.prompt.item_id, 2, raw))
    assert result.observation.raw == raw
    assert result.normalized == facts.label
    assert result.status is Status.CORRECT


def test_prompt_and_hint_are_public():
    prompt = practice(C4, GB4, 1).prompt
    assert set(asdict(prompt)) == {"item_id", "revision", "start", "end"}
    assert prompt.item_id != practice(C4, GB4, 1).prompt.item_id
    assert prompt.question == "Name the ascending interval from C4 to G♭4."
    assert prompt.hint == "Count both endpoint letters first. Then check the semitones."


def test_attempts_and_expectation_are_independent():
    item = practice(C4, GB4, 1)
    expected = item.worked_solution()
    first = Submission(item.prompt.item_id, 1, "A4")
    wrong = grade(item, first)
    right = grade(item, replace(first, raw="d5"))
    assert wrong.status is Status.INCORRECT
    assert "Equal semitone counts" in wrong.reason
    assert right.status is Status.CORRECT
    assert item.worked_solution() == expected
    changed = replace(item, _facts=measure(C4, Pitch("F", 1, 4)))
    assert grade(changed, first).status is Status.REVIEW
    with pytest.raises(IntervalError):
        changed.worked_solution()
    assert (wrong.observation.raw, right.observation.raw) == ("A4", "d5")
    with pytest.raises(FrozenInstanceError):
        first.raw = "d5"


@pytest.mark.parametrize(
    "changes",
    [
        None,
        {"label": None},
        {"label": Label("A", 4)},
        {"label": Label("P", 5)},
        {"letter_count": 4},
        {"semitones": 7},
        {"name": "augmented fourth"},
    ],
)
def test_invalid_key_blocks_grading_and_solution(changes):
    item = practice(C4, GB4, 1)
    facts = None if changes is None else replace(item._facts, **changes)
    damaged = replace(item, _facts=facts)
    for raw in ("A4", "d5", " P5 "):
        answer = Submission(item.prompt.item_id, 1, raw)
        decision = grade(damaged, answer)
        assert decision.status is Status.REVIEW
        assert decision.observation is answer
        assert answer.raw == raw
    with pytest.raises(IntervalError):
        damaged.worked_solution()


@pytest.mark.parametrize("alteration,raw", [(0, "m3"), (-1, "M3")])
def test_case_changes_quality(alteration, raw):
    item = practice(C4, Pitch("E", alteration, 4), 1)
    result = grade(item, Submission(item.prompt.item_id, 1, raw))
    assert result.status is Status.INCORRECT
    assert "quality" in result.reason


@pytest.mark.parametrize(
    "changes,status",
    [
        ({"raw": Mark.BLANK}, Status.UNANSWERED),
        ({"raw": Mark.UNREADABLE}, Status.UNREADABLE),
        ({"task": "construction"}, Status.UNSUPPORTED),
        ({"revision": 1}, Status.REVIEW),
        ({"revision": 2.0}, Status.REVIEW),
        ({"revision": "2"}, Status.REVIEW),
        ({"item_id": "other", "raw": Mark.BLANK}, Status.REVIEW),
        ({"raw": None}, Status.REVIEW),
        ({"raw": ""}, Status.REVIEW),
        ({"raw": "blank"}, Status.REVIEW),
        ({"raw": " "}, Status.REVIEW),
        ({"raw": "A4 or d5"}, Status.REVIEW),
        ({"raw": "unreadable"}, Status.REVIEW),
    ],
)
def test_no_fabricated_verdict(changes, status):
    item = practice(C4, GB4, 2)
    answer = replace(Submission(item.prompt.item_id, 2, "d5"), **changes)
    result = grade(item, answer)
    assert result.observation == answer
    assert result.normalized is None
    assert result.status is status
    assert result.reason


@pytest.mark.parametrize("args", [("H", 0, 4), ("C", None, 4), ("G", 0, 4.5)])
def test_invalid_pitch(args):
    with pytest.raises(IntervalError):
        Pitch(*args)


@pytest.mark.parametrize("revision", [True, 1.0, "1", None, 0, -1])
def test_invalid_practice_revision(revision):
    with pytest.raises(ValueError, match="revision"):
        practice(C4, GB4, revision)


@pytest.mark.parametrize(
    "start,end",
    [
        (C4, Pitch("B", 0, 3)),
        (C4, Pitch("D", 0, 5)),
        (C4, C4),
        (Pitch("C", 1, 4), Pitch("D", -1, 4)),
        (Pitch("C", -1, 4), Pitch("D", 1, 4)),
    ],
)
def test_outside_ascending_simple_scope(start, end):
    with pytest.raises(IntervalError):
        practice(start, end, 1)


def test_adapter_failure(monkeypatch):
    item = practice(C4, GB4, 1)

    def fail(*args):
        raise RuntimeError("synthetic failure")

    monkeypatch.setattr("etude.theory.interval.interval.Interval", fail)
    with pytest.raises(IntervalError, match="calculation failed"):
        practice(C4, GB4, 1)
    answer = Submission(item.prompt.item_id, 1, "d5")
    assert grade(item, answer).status is Status.REVIEW
    with pytest.raises(IntervalError):
        item.worked_solution()


def test_example_solution_is_not_an_attempt(capsys):
    main()
    output = capsys.readouterr().out
    assert "A4 — Incorrect" in output
    assert "d5 — Correct" in output
    assert "Requested solution: C4 to G♭4" in output
    assert output.endswith("Correct attempts: 1\n")
