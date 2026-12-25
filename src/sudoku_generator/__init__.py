"""Sudoku puzzle generator with unique-solution guarantee, built from scratch."""

from .sudoku import count_solutions, generate_full_grid, generate_puzzle

__version__ = "0.1.0"

__all__ = ["generate_full_grid", "generate_puzzle", "count_solutions"]
