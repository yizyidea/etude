"""One session per tutor. Only the host can append public measurements."""

from etude.application.interval import Exercise
from etude.providers.gateway import (
    Call,
    Failure,
    Gateway,
    Message,
    Reply,
    Request,
    Result,
    Student,
)
from etude.theory.interval import IntervalError, measure

INSTRUCTIONS = (
    "Teach music theory briefly. Ask for clarification when context is missing. "
    "Use measure_interval for each new ascending interval, preserving spelling. "
    "For a changed upper note keep the previous start. Explain the returned "
    "letter count, semitones and name. Use checked results for comparisons. "
    "Never invent measurements. Compare sounds in twelve-tone equal temperament."
)


class Tutor:
    def __init__(self, gateway: Gateway, *, exercise: Exercise | None = None):
        self.gateway = gateway
        self._exercise = exercise
        self._history: tuple[Message, ...] = ()
        self.last_result: Result | None = None
        self._ids: set[str] = set()

    @property
    def history(self) -> tuple[Message, ...]:
        return self._history

    def ask(self, text: str) -> Reply | Failure:
        self.last_result = None
        if not isinstance(text, str) or not text.strip():
            return Failure.INVALID
        if self._exercise is not None:
            # No model input or output is permitted during hint-only practice.
            return Reply(self._exercise.prompt.hint)
        deadline = self.gateway.clock() + 30
        messages = (*self._history, Student(text))
        for turn in range(2):
            answer = self.gateway.invoke(Request(INSTRUCTIONS, messages), deadline)
            if isinstance(answer, Failure):
                return answer
            if isinstance(answer, Reply):
                self._history = (*messages, answer)
                return answer
            if not isinstance(answer, Call):
                return Failure.INVALID
            if answer.call_id in self._ids or any(
                isinstance(m, Call) and (m.start, m.end) == (answer.start, answer.end)
                for m in messages[len(self._history) :]
            ):
                return self.gateway.reject_call(Failure.REPEAT)
            self._ids.add(answer.call_id)
            if turn:
                return self.gateway.reject_call(Failure.LIMIT)
            if self.gateway.clock() >= deadline:
                return self.gateway.reject_call(Failure.TIMEOUT)
            try:
                facts = measure(answer.start, answer.end)
            except IntervalError:
                return self.gateway.reject_call(Failure.THEORY)
            self.last_result = Result(answer.call_id, facts)
            messages = (*messages, answer, self.last_result)
        return Failure.LIMIT
