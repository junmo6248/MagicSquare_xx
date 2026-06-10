import pytest

from entity import LINE_IDS, MAGIC, PASS_GRID
from validate_lines import ValidateResult, validate_lines


def test_kim_minsu_rows_cols_34_diagonals_31_returns_fail():
    # Test ID: T-LOGIC-003 | FR-3 / SC-3
    # Arrange — 행 R1~R4=34, 열 C1~C4=34, D1=31, D2=31
    kim_minsu_grid = [
        [1, 4, 16, 13],
        [16, 6, 8, 4],
        [16, 9, 8, 1],
        [1, 15, 2, 16],
    ]

    # Act
    result = validate_lines(kim_minsu_grid)

    # Assert
    assert result["status"] == "fail"
    assert set(result["failed_lines"]) == {"D1", "D2"}


def test_rows_cols_ok_diagonals_not_checked_returns_incomplete():
    # Test ID: T-LOGIC-001 | FR-1 / SC-1
    pytest.fail("RED skeleton T-LOGIC-001")


def test_pass_grid_all_ten_lines_34_returns_pass():
    # Test ID: T-LOGIC-002 | FR-2 / SC-2
    pytest.fail("RED skeleton T-LOGIC-002")
