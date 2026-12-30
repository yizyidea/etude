"""Responses API codec. Stage A has no HTTP sender or live unlock switch."""

import json
from collections.abc import Callable
from dataclasses import asdict, dataclass, replace
from time import monotonic

from etude.providers.budget import BudgetError, Ledger, Rates
from etude.providers.gateway import (
    OPERATION,
    Call,
    Failure,
    Message,
    Reply,
    Request,
    Response,
    Student,
    Usage,
    parse_call,
    reply,
)

MODEL = "gpt-5.4-mini-2026-03-17"
# Standard, uncached text rates checked 2026-12-30. Recheck before Stage B.
# https://developers.openai.com/api/docs/models/gpt-5.4-mini
RATES = Rates(750, 4500)
INPUT_LIMIT = 12000
type Wire = dict[str, object]
type FakeTransport = Callable[[Wire, float], tuple[int, str]]


def schema() -> Wire:
    pitch = {
        "type": "object",
        "additionalProperties": False,
        "required": ["letter", "alteration", "octave"],
        "properties": {
            "letter": {"type": "string", "enum": list("ABCDEFG")},
            "alteration": {"type": "integer", "enum": [-1, 0, 1]},
            "octave": {"type": "integer", "minimum": 0, "maximum": 9},
        },
    }
    return {
        "type": "function",
        "name": OPERATION,
        "strict": True,
        "description": "Measure a simple ascending interval. Flat -1, sharp 1.",
        "parameters": {
            "type": "object",
            "additionalProperties": False,
            "required": ["start", "end"],
            "properties": {"start": pitch, "end": pitch},
        },
    }


def encode(message: Message) -> Wire:
    if isinstance(message, (Student, Reply)):
        return {
            "role": "user" if isinstance(message, Student) else "assistant",
            "content": message.text,
        }
    if isinstance(message, Call):
        return {
            "type": "function_call",
            "call_id": message.call_id,
            "name": OPERATION,
            "arguments": json.dumps(
                {"start": asdict(message.start), "end": asdict(message.end)}
            ),
        }
    return {
        "type": "function_call_output",
        "call_id": message.call_id,
        "output": json.dumps(asdict(message.facts)),
    }


def unique(pairs: list[tuple[str, object]]) -> Wire:
    fields = dict(pairs)
    if len(fields) != len(pairs):
        raise ValueError
    return fields


def decode(body: str) -> Response:
    try:
        data = json.loads(body, object_pairs_hook=unique)
        if not isinstance(data, dict):
            return Response(Failure.INVALID)
        model = data.get("model")
        if model is not None and model != MODEL:
            return Response(Failure.INVALID)
        usage = None
        if data.get("usage") is not None:
            units = data["usage"]
            usage = Usage(units["input_tokens"], units["output_tokens"])
        if data.get("status") != "completed" or data.get("error") is not None:
            return Response(Failure.INVALID, model, usage)
        match data.get("output"):
            case [
                {
                    "type": "function_call",
                    "name": name,
                    "arguments": str(raw),
                    "call_id": cid,
                    **extra,
                }
            ] if (
                extra.keys() <= {"id", "status"}
                and extra.get("status", "completed") == "completed"
            ):
                try:
                    answer = parse_call(
                        cid, name, json.loads(raw, object_pairs_hook=unique)
                    )
                except (ValueError, RecursionError):
                    answer = Failure.INVALID
                return Response(answer, model, usage)
            case [
                {
                    "type": "message",
                    "role": "assistant",
                    "content": [part],
                    "status": "completed",
                }
            ]:
                match part:
                    case {"type": "refusal"}:
                        return Response(Failure.REFUSED, model, usage)
                    case {"type": "output_text", "text": text}:
                        return Response(reply(text), model, usage)
        return Response(Failure.INVALID, model, usage)
    except (ValueError, TypeError, KeyError, RecursionError):
        return Response(Failure.INVALID)


def live_gate(has_credential: bool) -> Failure:
    return Failure.HOLD if has_credential else Failure.KEY


@dataclass
class OpenAI:
    """Only synthetic transport is injectable. No credential enters the codec."""

    fake: FakeTransport
    ledger: Ledger
    name = "openai_simulated"

    def supports_tools(self, model: str) -> bool:
        return model == MODEL

    def invoke(self, model: str, request: Request, timeout: float) -> Response:
        if not self.supports_tools(model):
            return Response(Failure.UNSUPPORTED)
        deadline = monotonic() + timeout
        payload: Wire = {
            "model": model,
            "instructions": request.instructions,
            "input": [encode(m) for m in request.messages],
            "tools": [schema()],
            "parallel_tool_calls": False,
            "store": False,
            "reasoning": {"effort": "none"},
            "max_output_tokens": request.max_output,
        }
        # Synthetic envelope only. Stage B must verify provider framing overhead.
        if (
            type(request.max_output) is not int
            or not 16 <= request.max_output <= 1000
            or len(json.dumps(payload).encode()) + 2048 > INPUT_LIMIT
        ):
            return Response(Failure.BUDGET)
        bound = RATES.estimate(Usage(INPUT_LIMIT, request.max_output))
        try:
            ticket = self.ledger.reserve(bound)
            remaining = deadline - monotonic()
            if remaining <= 0:
                return Response(Failure.TIMEOUT)
            status, body = self.fake(payload, remaining)
            if status == 429:
                return Response(Failure.RATE)
            if status != 200:
                return Response(Failure.ERROR)
            response = decode(body)
            usage = response.usage
            if usage and response.model == model:
                if (
                    usage.input_tokens > INPUT_LIMIT
                    or usage.output_tokens > request.max_output
                ):
                    return Response(Failure.BUDGET, model, usage)
                cost = RATES.estimate(usage)
                self.ledger.settle(ticket, cost)
                response = replace(response, estimated_usd_nano=cost)
            return response
        except BudgetError:
            return Response(Failure.BUDGET)
