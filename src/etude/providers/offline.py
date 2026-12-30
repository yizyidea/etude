"""Two synthetic wire formats. Neither adapter has a network transport."""

from collections.abc import Callable
from dataclasses import dataclass

from etude.providers.gateway import Failure, Request, Response, parse_call, reply

type Script = Callable[[Request], object]


def fault(value: object) -> Failure:
    return {
        "timeout": Failure.TIMEOUT,
        "refusal": Failure.REFUSED,
        "rate_limit": Failure.RATE,
    }.get(str(value), Failure.INVALID)


@dataclass
class MockA:
    script: Script
    name = "mock_a"

    def supports_tools(self, model: str) -> bool:
        return model in ("fixture_1", "fixture_2")

    def invoke(self, model: str, request: Request, timeout: float) -> Response:
        match self.script(request):
            case {"text": text, **rest} if not rest:
                return Response(reply(text), model)
            case {"id": cid, "action": name, "args": args, **rest} if not rest:
                return Response(parse_call(cid, name, args), model)
            case {"error": error, **rest} if not rest:
                return Response(fault(error), model)
        return Response(Failure.INVALID, model)


@dataclass
class MockB:
    script: Script
    name = "mock_b"

    def supports_tools(self, model: str) -> bool:
        return model == "fixture_2"

    def invoke(self, model: str, request: Request, timeout: float) -> Response:
        match self.script(request):
            case ["say", text]:
                return Response(reply(text), model)
            case ["invoke", name, args, cid]:
                return Response(parse_call(cid, name, args), model)
            case ["failure", reason]:
                return Response(fault(reason), model)
        return Response(Failure.INVALID, model)
