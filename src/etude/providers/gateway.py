"""Provider-neutral dialogue, action validation and content-free diagnostics."""

import re
from collections.abc import Callable
from dataclasses import dataclass, replace
from enum import StrEnum
from hashlib import sha256
from time import monotonic
from typing import Protocol
from uuid import uuid4

from etude.theory.interval import IntervalFacts, Pitch

PROMPT_VERSION = "tutor-v1"
SCHEMA_VERSION = "interval-v1"
OPERATION = "measure_interval"


class Failure(StrEnum):
    INVALID = "invalid_response"
    FORBIDDEN = "forbidden_action"
    UNSUPPORTED = "unsupported_model"
    TIMEOUT = "timeout"
    REFUSED = "refusal"
    RATE = "rate_limit"
    ERROR = "provider_failure"
    LIMIT = "turn_limit"
    REPEAT = "repeated_call"
    THEORY = "unsupported_interval"
    BUDGET = "budget_unavailable"
    KEY = "missing_credentials"
    HOLD = "live_disabled"


@dataclass(frozen=True)
class Student:
    text: str


@dataclass(frozen=True)
class Reply:
    text: str


@dataclass(frozen=True)
class Call:
    call_id: str
    start: Pitch
    end: Pitch


@dataclass(frozen=True)
class Result:
    call_id: str
    facts: IntervalFacts


type Message = Student | Reply | Call | Result
type Answer = Call | Reply | Failure


@dataclass(frozen=True)
class Request:
    instructions: str
    messages: tuple[Message, ...]
    max_output: int = 1000


def pitch(value: object) -> Pitch:
    if not isinstance(value, dict) or value.keys() != {
        "letter",
        "alteration",
        "octave",
    }:
        raise ValueError
    return Pitch(value["letter"], value["alteration"], value["octave"])


def valid_id(cid: object) -> bool:
    return isinstance(cid, str) and bool(re.fullmatch(r"[A-Za-z0-9_-]{1,128}", cid))


def parse_call(cid: object, name: object, args: object) -> Call | Failure:
    if name != OPERATION:
        return Failure.FORBIDDEN
    if not isinstance(cid, str) or not valid_id(cid):
        return Failure.INVALID
    if not isinstance(args, dict) or args.keys() != {"start", "end"}:
        return Failure.INVALID
    try:
        return Call(cid, pitch(args["start"]), pitch(args["end"]))
    except ValueError:
        return Failure.INVALID


def reply(value: object) -> Reply | Failure:
    if isinstance(value, str) and value.strip():
        return Reply(value)
    return Failure.INVALID


@dataclass(frozen=True)
class Usage:
    input_tokens: int
    output_tokens: int

    def __post_init__(self) -> None:
        if any(
            type(n) is not int or n < 0 for n in (self.input_tokens, self.output_tokens)
        ):
            raise ValueError


@dataclass(frozen=True)
class Response:
    answer: Answer
    model: str | None = None
    usage: Usage | None = None
    estimated_usd_nano: int | None = None


class Adapter(Protocol):
    @property
    def name(self) -> str: ...
    def supports_tools(self, model: str) -> bool: ...
    def invoke(self, model: str, request: Request, timeout: float) -> Response: ...


@dataclass(frozen=True)
class Trace:
    run_id: str
    dispatch_id: str
    adapter: str
    requested_model: str
    returned_model: str | None
    call_digest: str | None
    elapsed_seconds: float
    usage: Usage | None
    estimated_usd_nano: int | None
    failure: Failure | None
    prompt: str = PROMPT_VERSION
    schema: str = SCHEMA_VERSION


class Gateway:
    def __init__(
        self,
        adapter: Adapter,
        model: str,
        *,
        clock: Callable[[], float] = monotonic,
    ):
        self.adapter = adapter
        self.model = model
        self.clock = clock
        self.run_id = uuid4().hex
        self.traces: list[Trace] = []

    def reject_call(self, failure: Failure) -> Failure:
        """Attach host rejection to its dispatch in this synchronous run."""
        self.traces[-1] = replace(self.traces[-1], failure=failure)
        return failure

    def invoke(self, request: Request, deadline: float) -> Answer:
        if not request.messages:
            return Failure.INVALID
        if not self.adapter.supports_tools(self.model):
            return Failure.UNSUPPORTED
        start = self.clock()
        if start >= deadline:
            return Failure.TIMEOUT
        try:
            response = self.adapter.invoke(self.model, request, deadline - start)
        except TimeoutError:
            response = Response(Failure.TIMEOUT)
        except Exception:
            response = Response(Failure.ERROR)
        now = self.clock()
        answer = response.answer
        if isinstance(answer, Call):
            if (
                not isinstance(answer.start, Pitch)
                or not isinstance(answer.end, Pitch)
                or not valid_id(answer.call_id)
            ):
                answer = Failure.INVALID
        elif not isinstance(answer, (Reply, Failure)):
            answer = Failure.INVALID
        last = request.messages[-1]
        cid = (
            answer.call_id
            if isinstance(answer, Call)
            else (last.call_id if isinstance(last, Result) else None)
        )
        if now >= deadline:
            answer = Failure.TIMEOUT
        usage = response.usage
        self.traces.append(
            Trace(
                self.run_id,
                uuid4().hex,
                self.adapter.name,
                self.model,
                response.model,
                sha256(cid.encode()).hexdigest() if cid else None,
                now - start,
                usage,
                response.estimated_usd_nano if usage else None,
                answer if isinstance(answer, Failure) else None,
            )
        )
        return answer
