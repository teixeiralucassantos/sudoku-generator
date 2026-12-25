# sudoku-generator

A Sudoku puzzle generator - built entirely from scratch - produces
a full valid 9x9 solution by randomized backtracking, then removes
cells one at a time, keeping each removal only if the puzzle still
has exactly one solution, until no more cells can be removed
without breaking that guarantee.

## Decisions worth knowing

- **A full grid is just backtracking with shuffled digit order**: a
  complete Sudoku solution is built the same way a solver fills one
  in - cell by cell, skipping digits that conflict with the row,
  column, or 3x3 box - except the digit order tried at each cell is
  shuffled first, which is what makes repeated runs produce
  different grids.
- **Removing a cell requires counting solutions, not just solving
  once**: a solution always exists after erasing a cell (the
  original one), so what must actually be checked is whether
  erasing it opened up a *second* valid way to fill the grid.
  `count_solutions` stops the moment it finds a second solution,
  keeping every removal check fast.
- **Cells are tried for removal in random order**: a fixed removal
  order (row by row) would give every puzzle a repetitive, formulaic
  clue pattern - shuffling gives each generated puzzle a visually
  different layout.

## Usage

```python
from sudoku_generator import generate_puzzle

puzzle, solution = generate_puzzle()
```

## Tests

`pytest` (5 tests, including a sanity check that the
uniqueness-detection logic itself correctly flags a clearly
non-unique grid) plus an end-to-end demo: a timed full generation
run, with the resulting puzzle checked for a reasonable clue count,
exactly one solution, and full consistency with its stored answer
key.

- `test_the_generated_puzzle_has_exactly_one_solution` is the
  strongest available correctness check - it doesn't just trust
  that removal logic *should* preserve uniqueness, it independently
  re-runs the solution counter against the finished puzzle.

## Known limitations

- Generation time varies with randomness - most runs finish in a
  couple of seconds, but an unlucky sequence of removal attempts
  can occasionally take noticeably longer, since each attempted
  removal re-solves a nearly-complete grid to check uniqueness.
- Does not target a specific difficulty level or clue count - it
  simply removes as many cells as it can while preserving
  uniqueness, which produces puzzles of varying (typically
  moderate-to-hard) difficulty rather than a chosen one.
