"""Prepare or score the self-contained Dragon Agents decision fixtures."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from .validate_codex import ROOT


def score(cases: list[dict], response: dict) -> dict[str, str]:
    answers = response["answers"]
    by_seat = {entry["seat"]: entry["choice"] for entry in answers}
    if len(by_seat) != len(answers):
        raise ValueError("duplicate seat in model answers")
    expected = {case["seat"]: case["answer"] for case in cases}
    unknown = set(by_seat) - expected.keys()
    if unknown:
        raise ValueError(
            f"unknown seats in model answers: {', '.join(sorted(unknown))}"
        )
    outcomes = {}
    for seat, choice in expected.items():
        if seat not in by_seat:
            outcomes[seat] = "missing"
        else:
            outcomes[seat] = "pass" if by_seat[seat] == choice else "fail"
    return outcomes


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "answer_file", type=Path, nargs="?", help="grade a model answer JSON file"
    )
    args = parser.parse_args()
    cases = json.loads((ROOT / "evals/decision-cases.json").read_text(encoding="utf-8"))
    if args.answer_file is None:
        # Keep the scorer's answer key out of the prompt sent to the model.
        prompt = [
            {key: value for key, value in case.items() if key != "answer"}
            for case in cases
        ]
        print(json.dumps(prompt))
        return 0

    try:
        response = json.loads(args.answer_file.read_text(encoding="utf-8"))
        outcomes = score(cases, response)
    except (OSError, ValueError, TypeError, KeyError) as error:
        parser.error(str(error))
    print(
        json.dumps(
            {"passed": list(outcomes.values()).count("pass"), "seats": outcomes},
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
