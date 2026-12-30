"""Synthetic, deterministic tutor demonstration. No model inference offline."""

import argparse
import os
import re
from dataclasses import asdict

from etude.application.interval import explain
from etude.application.tutor import Tutor
from etude.providers.gateway import (
    OPERATION,
    Call,
    Failure,
    Gateway,
    Request,
    Result,
    Student,
)
from etude.providers.offline import MockA
from etude.providers.openai import live_gate

SCENARIOS = (
    (
        "How do I name C4 to F♯4?",
        "What if the top note is G♭4 instead?",
        "Why do these sound alike?",
    ),
    ("What if I change the upper note?",),
)


def simulate(request: Request) -> object:
    """Tiny offline policy for spelled pitches and pairwise comparisons."""
    last = request.messages[-1]
    if isinstance(last, Result):
        return {"text": explain(last.facts)}
    assert isinstance(last, Student)
    previous = [m.facts for m in request.messages if isinstance(m, Result)]
    notes = [
        {
            "letter": letter,
            "alteration": {"": 0, "♯": 1, "#": 1, "b": -1, "♭": -1}[sign],
            "octave": int(octave),
        }
        for letter, sign, octave in re.findall(
            r"\b([A-G])([♯♭#b]?)([0-9])\b", last.text
        )
    ]
    if len(notes) == 1 and previous:
        notes.insert(0, asdict(previous[-1].start))
    if len(notes) == 2:
        return {
            "id": f"demo_{len(previous) + 1}",
            "action": OPERATION,
            "args": {"start": notes[0], "end": notes[1]},
        }
    if not notes and len(previous) >= 2:
        first, second = previous[-2:]
        if first.start == second.start and first.semitones == second.semitones:
            return {
                "text": f"Both span {first.semitones} semitones from "
                f"{first.start} in equal temperament, so they sound alike. "
                f"The spellings {first.end} and {second.end} give "
                f"{first.name} and {second.name}, respectively."
            }
    return {"text": "Which two pitches should we compare, including octaves?"}


def demo(gateway: Gateway) -> int:
    for prompts in SCENARIOS:
        tutor = Tutor(gateway)
        print("New session")
        for prompt in prompts:
            print("Student:", prompt)
            offset = len(tutor.history)
            answer = tutor.ask(prompt)
            if isinstance(answer, Failure):
                print("Stopped:", answer.value)
                return 1
            for message in tutor.history[offset:]:
                if isinstance(message, Call):
                    print(message.call_id, OPERATION, message.start, message.end)
                if isinstance(message, Result):
                    print(message.call_id, explain(message.facts))
            print("Tutor:", answer.text)
    return 0


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--live", action="store_true")
    args = parser.parse_args()
    if args.live:
        failure = live_gate(bool(os.environ.get("OPENAI_API_KEY")))
        parser.error(
            f"{failure.value}. Live mode disabled pending owner credit confirmation. "
            "Omit --live for the offline demo."
        )
    print("Offline simulation")
    return demo(Gateway(MockA(simulate), "fixture_1"))


if __name__ == "__main__":
    raise SystemExit(main())
