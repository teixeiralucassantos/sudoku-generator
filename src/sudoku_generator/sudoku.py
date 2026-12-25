"""A Sudoku puzzle generator - built from scratch - produces a
full valid 9x9 solution by randomized backtracking, then removes
cells one at a time, keeping each removal only if the puzzle still
has exactly one solution, until no more cells can be removed
without breaking that guarantee.

## Why generating a full grid is just backtracking with shuffled
choices

A complete, valid Sudoku grid is itself just a solution to an empty
Sudoku puzzle - so it's built the same way a solver would fill one
in, cell by cell, trying digits 1-9 and backtracking on conflict,
except the digit order tried at each cell is shuffled randomly
first. This single change is what makes repeated runs produce
different grids instead of the same one every time, while every
other part of the logic - skipping digits that conflict with the
row, column, or 3x3 box - stays exactly like ordinary backtracking.

## Why removing a cell needs counting solutions, not just solving once

A puzzle is only well-formed if it has exactly one solution - a
cell can safely be erased only if doing so doesn't open up a second
valid way to fill the grid. Simply confirming "a solution still
exists" after erasing a cell isn't enough, since a solution always
exists (the original one); what must be checked is that no
*additional* solution has become possible. `_count_solutions` stops
counting the moment it finds a second solution (there's no need to
keep searching once uniqueness is already disproved), which keeps
every removal check fast.

## Why cells are tried for removal in random order

Always removing cells in the same fixed order (say, row by row)
would produce puzzles with a very characteristic, repetitive
"shape" to their remaining clues - shuffling the order cells are
considered for removal is what gives each generated puzzle a
visually different, non-formulaic pattern of filled and empty
cells.
"""

from __future__ import annotations

import random

__all__ = ["generate_full_grid", "generate_puzzle", "count_solutions"]

_BOX_STARTS = [(0, 0), (0, 3), (0, 6), (3, 0), (3, 3), (3, 6), (6, 0), (6, 3), (6, 6)]


def _box_start(row, col):
    return (row // 3) * 3, (col // 3) * 3


def _is_valid(grid, row, col, digit):
    if digit in grid[row]:
        return False
    if digit in (grid[r][col] for r in range(9)):
        return False
    box_r, box_c = _box_start(row, col)
    for r in range(box_r, box_r + 3):
        for c in range(box_c, box_c + 3):
            if grid[r][c] == digit:
                return False
    return True


def generate_full_grid(rng=None):
    """Returns a complete, valid 9x9 Sudoku solution, filled by
    backtracking with digit order shuffled at each cell."""
    rng = rng or random.Random()
    grid = [[0] * 9 for _ in range(9)]

    def backtrack(index):
        if index == 81:
            return True
        row, col = divmod(index, 9)
        digits = list(range(1, 10))
        rng.shuffle(digits)
        for digit in digits:
            if _is_valid(grid, row, col, digit):
                grid[row][col] = digit
                if backtrack(index + 1):
                    return True
                grid[row][col] = 0
        return False

    backtrack(0)
    return grid


def count_solutions(grid, limit=2):
    """Returns the number of solutions `grid` has, stopping early
    once `limit` is reached."""
    work = [row[:] for row in grid]
    found = [0]

    def backtrack(index):
        if found[0] >= limit:
            return
        if index == 81:
            found[0] += 1
            return
        row, col = divmod(index, 9)
        if work[row][col] != 0:
            backtrack(index + 1)
            return
        for digit in range(1, 10):
            if _is_valid(work, row, col, digit):
                work[row][col] = digit
                backtrack(index + 1)
                work[row][col] = 0
                if found[0] >= limit:
                    return

    backtrack(0)
    return found[0]


def generate_puzzle(rng=None):
    """Returns `(puzzle, solution)`: `solution` is a complete valid
    grid, and `puzzle` is it with as many cells erased (set to `0`)
    as possible while keeping exactly one solution."""
    rng = rng or random.Random()
    solution = generate_full_grid(rng)
    puzzle = [row[:] for row in solution]

    cells = [(r, c) for r in range(9) for c in range(9)]
    rng.shuffle(cells)

    for row, col in cells:
        removed_value = puzzle[row][col]
        puzzle[row][col] = 0
        if count_solutions(puzzle, limit=2) != 1:
            puzzle[row][col] = removed_value

    return puzzle, solution
