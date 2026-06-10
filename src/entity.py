"""Entity — 4×4 마방진 도메인 상수·선 정의."""

MAGIC = 34
GRID_SIZE = 4
BLANK = 0
CELL_MIN = 1
CELL_MAX = 16

ROW_LINES = ("R1", "R2", "R3", "R4")
COL_LINES = ("C1", "C2", "C3", "C4")
DIAG_LINES = ("D1", "D2")
LINE_IDS = ROW_LINES + COL_LINES + DIAG_LINES

LINE_INDEXES: dict[str, list[tuple[int, int]]] = {
    "R1": [(0, c) for c in range(GRID_SIZE)],
    "R2": [(1, c) for c in range(GRID_SIZE)],
    "R3": [(2, c) for c in range(GRID_SIZE)],
    "R4": [(3, c) for c in range(GRID_SIZE)],
    "C1": [(r, 0) for r in range(GRID_SIZE)],
    "C2": [(r, 1) for r in range(GRID_SIZE)],
    "C3": [(r, 2) for r in range(GRID_SIZE)],
    "C4": [(r, 3) for r in range(GRID_SIZE)],
    "D1": [(i, i) for i in range(GRID_SIZE)],
    "D2": [(i, GRID_SIZE - 1 - i) for i in range(GRID_SIZE)],
}

# 10선 모두 합=34 (통과 회귀 기준)
PASS_GRID: list[list[int]] = [
    [16, 3, 2, 13],
    [5, 10, 11, 8],
    [9, 6, 7, 12],
    [4, 15, 14, 1],
]

# 김민수 회귀(행·열=34, D1·D2=31 → fail): Boundary tests/ RED에서 fixture로 고정
