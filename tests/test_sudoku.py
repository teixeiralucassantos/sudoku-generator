import random

from sudoku_generator import count_solutions, generate_full_grid, generate_puzzle


def _is_valid_full_grid(grid):
    for row in grid:
        if sorted(row) != list(range(1, 10)):
            return False
    for c in range(9):
        if sorted(grid[r][c] for r in range(9)) != list(range(1, 10)):
            return False
    for br in range(0, 9, 3):
        for bc in range(0, 9, 3):
            box = [grid[r][c] for r in range(br, br + 3) for c in range(bc, bc + 3)]
            if sorted(box) != list(range(1, 10)):
                return False
    return True


class TestGenerateFullGrid:
    def test_produces_a_valid_sudoku_solution(self):
        grid = generate_full_grid(random.Random(1))
        assert _is_valid_full_grid(grid)

    def test_different_seeds_produce_different_grids(self):
        grids = [generate_full_grid(random.Random(seed)) for seed in range(3)]
        assert not (grids[0] == grids[1] == grids[2])


class TestGeneratePuzzle:
    def test_the_puzzle_is_consistent_with_its_stored_solution(self):
        puzzle, solution = generate_puzzle(random.Random(7))
        assert _is_valid_full_grid(solution)
        for r in range(9):
            for c in range(9):
                if puzzle[r][c] != 0:
                    assert puzzle[r][c] == solution[r][c]

    def test_the_generated_puzzle_has_exactly_one_solution(self):
        puzzle, _ = generate_puzzle(random.Random(7))
        assert count_solutions(puzzle, limit=2) == 1


class TestCountSolutionsDetectsNonUniqueness:
    def test_a_grid_with_only_one_row_filled_has_multiple_solutions(self):
        """Sanity check for the uniqueness-checking logic itself:
        a grid missing 8 of its 9 rows is nowhere near constrained
        enough to have a single solution."""
        _, solution = generate_puzzle(random.Random(7))
        almost_empty = [row[:] for row in solution]
        for r in range(1, 9):
            for c in range(9):
                almost_empty[r][c] = 0
        assert count_solutions(almost_empty, limit=2) >= 2
