"""Direct Learn, Practice and Grade calls for interval naming."""

import re
from dataclasses import dataclass, field
from enum import Enum, StrEnum
from uuid import uuid4

from etude.theory.interval import IntervalError, IntervalFacts, Label, Pitch, measure


def explain(facts: IntervalFacts) -> str:
    positions = "position" if facts.letter_count == 1 else "positions"
    units = "semitone" if facts.semitones == 1 else "semitones"
    return (
        f"{facts.start} to {facts.end} spans {facts.letter_count} letter "
        f"{positions} and {facts.semitones} {units}, "
        f"giving a{'n' if facts.name.startswith('a') else ''} "
        f"{facts.name} ({facts.label})."
    )


@dataclass(frozen=True)
class Prompt:
    item_id: str
    revision: int
    start: Pitch
    end: Pitch

    @property
    def question(self) -> str:
        return f"Name the ascending interval from {self.start} to {self.end}."

    @property
    def hint(self) -> str:
        return "Count both endpoint letters first. Then check the semitones."


@dataclass(frozen=True)
class Exercise:
    """Host-only record. Release only the prompt during practice."""

    prompt: Prompt
    _facts: IntervalFacts = field(repr=False)

    def _verified_facts(self) -> IntervalFacts:
        """Verify the entire stored key against the prompt before using it."""
        expected = measure(self.prompt.start, self.prompt.end)
        if expected != self._facts:
            raise IntervalError("Missing or inconsistent exercise key.")
        return expected

    def worked_solution(self) -> str:
        return explain(self._verified_facts())


def practice(start: Pitch, end: Pitch, revision: int) -> Exercise:
    if type(revision) is not int or revision < 1:
        raise ValueError("Expected a positive item revision.")
    facts = measure(start, end)
    return Exercise(Prompt(uuid4().hex, revision, start, end), facts)


class Mark(Enum):
    BLANK = "blank"
    UNREADABLE = "unreadable"


@dataclass(frozen=True)
class Submission:
    item_id: str
    revision: int
    raw: str | Mark | None
    task: str = "interval-naming"


class Status(StrEnum):
    REVIEW = "Needs Review"
    UNSUPPORTED = "Unsupported"
    UNANSWERED = "Unanswered"
    UNREADABLE = "Unreadable"
    CORRECT = "Correct"
    INCORRECT = "Incorrect"


@dataclass(frozen=True)
class Decision:
    observation: Submission
    status: Status
    reason: str
    normalized: Label | None = None
    rubric: str = "interval-naming-v1"


def normalize(raw: str) -> Label | None:
    """Accept case-sensitive short labels, allowing surrounding/internal space."""
    match = re.fullmatch(r"\s*([PMmAd])\s*([1-8])\s*", raw)
    if not match:
        return None
    quality, number = match.groups()
    return Label(quality, int(number))


def grade(item: Exercise, answer: Submission) -> Decision:
    """Require both the written interval number and exact quality."""
    prompt = item.prompt
    if (
        answer.item_id != prompt.item_id
        or type(answer.revision) is not int
        or answer.revision != prompt.revision
    ):
        return Decision(answer, Status.REVIEW, "Check the item ID and revision.")
    if answer.task != "interval-naming":
        return Decision(answer, Status.UNSUPPORTED, "No rubric for this task.")
    if answer.raw is Mark.BLANK:
        return Decision(answer, Status.UNANSWERED, "Intentionally left blank.")
    if answer.raw is Mark.UNREADABLE:
        return Decision(answer, Status.UNREADABLE, "Please clarify the marks.")
    if not isinstance(answer.raw, str):
        return Decision(answer, Status.REVIEW, "Missing response.")
    label = normalize(answer.raw)
    if label is None:
        return Decision(answer, Status.REVIEW, "Clarify the interval label.")

    try:
        facts = item._verified_facts()
    except IntervalError:
        return Decision(answer, Status.REVIEW, "Could not verify the exercise key.")
    if label == facts.label:
        return Decision(answer, Status.CORRECT, explain(facts), label)
    if label.number != facts.label.number:
        reason = (
            f"You chose number {label.number}. Count the written letters from "
            f"{prompt.start} through {prompt.end}, including both endpoints. "
            "Equal semitone counts can have different interval numbers."
        )
    else:
        reason = (
            f"The number matches. Recheck quality {label.quality} "
            f"against the {facts.semitones}-semitone span."
        )
    return Decision(answer, Status.INCORRECT, reason, label)
