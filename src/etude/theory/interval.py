"""Map spelled pitches to immutable interval facts."""

from dataclasses import dataclass
from typing import Literal

from music21 import interval, pitch


class IntervalError(ValueError):
    """The inputs or calculation could not produce supported facts."""


@dataclass(frozen=True)
class Pitch:
    letter: Literal["A", "B", "C", "D", "E", "F", "G"]
    alteration: int
    octave: int

    def __post_init__(self) -> None:
        if (
            self.letter not in tuple("ABCDEFG")
            or type(self.alteration) is not int
            or self.alteration not in (-1, 0, 1)
            or type(self.octave) is not int
            or not 0 <= self.octave <= 9
        ):
            raise IntervalError("Use A-G, alteration -1/0/1 and octave 0-9.")

    def __str__(self) -> str:
        accidental = {-1: "♭", 0: "", 1: "♯"}[self.alteration]
        return f"{self.letter}{accidental}{self.octave}"


@dataclass(frozen=True)
class Label:
    quality: str
    number: int

    def __str__(self) -> str:
        return f"{self.quality}{self.number}"


@dataclass(frozen=True)
class IntervalFacts:
    start: Pitch
    end: Pitch
    letter_count: int
    semitones: int
    label: Label
    name: str
    direction: Literal["ascending"] = "ascending"


def _pitch(value: Pitch) -> pitch.Pitch:
    return pitch.Pitch(
        step=value.letter, accidental=value.alteration, octave=value.octave
    )


def measure(start: Pitch, end: Pitch) -> IntervalFacts:
    """Count both endpoints, preserving written spelling across octaves."""
    try:
        span = interval.Interval(_pitch(start), _pitch(end))
        number = span.generic.directed
        semitones = int(span.semitones)
        quality = str(span.specifier)
        name = span.niceName.lower()
    except Exception as exc:
        raise IntervalError("Interval calculation failed.") from exc

    if not (1 <= number <= 8 and semitones > 0):
        raise IntervalError("Expected a simple ascending interval.")
    if quality not in {"P", "M", "m", "A", "d"}:
        raise IntervalError("Unsupported interval quality.")
    return IntervalFacts(start, end, number, semitones, Label(quality, number), name)
