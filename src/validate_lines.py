"""Control — 10선 검증·판정."""

from typing import Literal, TypedDict


class ValidateResult(TypedDict):
    status: Literal["pass", "fail", "incomplete"]
    failed_lines: list[str]


def validate_lines(grid: list[list[int]]) -> ValidateResult:
    ...
