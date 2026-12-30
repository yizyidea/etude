"""Offline developer example using original synthetic inputs."""

from etude.application.interval import Status, Submission, explain, grade, practice
from etude.theory.interval import Pitch, measure


def main() -> None:
    start = Pitch("C", 0, 4)
    print(explain(measure(start, Pitch("F", 1, 4))))
    item = practice(start, Pitch("G", -1, 4), revision=1)
    prompt = item.prompt
    print(prompt.question)
    print(prompt.hint)
    attempts = []
    for raw in ("A4", "d5"):
        decision = grade(item, Submission(prompt.item_id, prompt.revision, raw))
        attempts.append(decision)
        print(f"{raw} — {decision.status}. {decision.reason}")
    print("Requested solution:", item.worked_solution())
    print("Correct attempts:", sum(a.status is Status.CORRECT for a in attempts))


if __name__ == "__main__":
    main()
