"""A reusable maze generator.
"""

import random
from typing import Any
from .grid import Grid, create_grid
from .pacman_maze import make_pacman_maze
from .pattern_42 import create_42
from .perfect_maze import carve_perfect_maze
from .solver import solve

Position = tuple[int, int]

class MazeGenerator:
"""Generate and solve a reusable maze.
"""
    def __init__(self, width: int, height: int, entry: Position,
                 exit_: Position, perfect: bool = False, # false = default
                 seed: int | None = None) -> None:
        """Check if the input is of the right types and values, initialize the maze.

        Parameters
        ----------
        width : int
            The width of the maze.
        height : int
            The height of the maze.
        entry : Position
            tuple[int, int]
            The entry position of the maze.
        exit_ : Position
            tuple[int, int]
            The exit position of the maze.
        perfect : bool, default=False
            Where True is a maze with one solution and False is a maze with
            multiple solutions (pacman style).
        seed : int or None, None=None
            Number that can be used to regenarate a specific maze, pass None
            to create a random maze.
        """
        self._check_types(width, height, entry, exit_, perfect, seed) # juiste waardes meegekregen?
        self._check_values(width, height, entry, exit_, perfect)
        self.width = width
        self.height = height
        self.entry = entry
        self.exit_ = exit_
        self.perfect = perfect
        self.seed = seed
        self.random = random.Random(seed) # instance of Random class from random 
        self.pattern_cells: set[Position] = set() # lege set voor tuples
        self.grid: Grid = create_grid(width, height) # start met verse grid om
        #crashes te voorkomen wanneer self.grid wordt gebruikt zonder eerst generate() te callen

    @staticmethod # hoeft self niet te gebruiken, dus eigenlijk een plain method
    #hier geplaatst vanwege organisatie
    def _check_types(width: Any, height: Any, entry: Any, exit_: Any, 
                     perfect: Any, seed: Any) -> None:
        """Check if the given values are of the right type.

        Parameters
        ----------
        width : Any
            Must be an int.
        height : Any
            Must be an int.
        entry : Any
            Must be a tuple of ints.
        exit_ : Any
            Must be a tuple of ints.
        perfect : Any
            Must be a bool.
        seed : Any
            Must be an int or None.

        Raises
        ------
        ValueError
            When an argument is not of the right type.
        """
        if not isinstance(width, int):
            raise ValueError("Width must be an integer")
        if not isinstance(height, int):
            raise ValueError("Height must be an integer")
        if not isinstance(entry, tuple) or len(entry) != 2:
            raise ValueError("Entry must be tuple of two integers: (x,y)")
        if not isinstance(entry[0], int) or not isinstance(entry[1], int):
            raise ValueError("Entry must be tuple of two integers: (x,y)")
        if not isinstance(exit_, tuple) or len(exit_) != 2:
            raise ValueError("Exit must be tuple of two integers: (x,y)")
        if not isinstance(exit_[0], int) or not isinstance(exit_[1], int):
            raise ValueError("Exit must be tuple of two integers: (x,y)")
        if not isinstance(perfect, bool):
            raise ValueError("Perfect must be set to True or False")
        if seed is not None and not isinstance(seed, int):
            raise ValueError("Seed must be an integer or None")

    @staticmethod
    def _check_values(width: int, height: int, entry: Position,
                      exit_: Position, perfect: bool) -> None:
        """Check if the given values are valid for this maze.

        Parameters
        ----------
        width : int
            Has to be inside the maze and must be big enough when in pacman mode.
        height : int
            Has to be inside the maze and must be big enough when in pacman mode.
        entry : Position
            tuple[int, int]
            Must be inside the maze and must be different than the exit.
        exit_ : Position
            tuple[int, int]
            Must be inside the maze and must be different than the entry.
        perfect : bool
            The maze must be big enough for two loops when not perfect (pacman).

        Raises
        ------
        ValueError
            When a value is suitable for this maze.
        """
        if width < 1 or height < 1:
            raise ValueError("Maze dimentions must be positive")
        if not perfect and (min(width, height) < 2 or width * height < 6):
            raise ValueError("Maze must fit at least two loops in pacman mode"
                             " (non-perfect maze)")
        for name, (x,y) in (("Entry", entry), ("Exit", exit_)):
            if not (0 <= x < width and 0 <= y < height):
                raise ValueError(f"{name} is outside of the maze")
        if entry == exit_:
            raise ValueError("Entry and exit must be different from each other")


    def generate(self) -> Grid:
        """Generate a perfect or pacman maze.

        Create a grid consisting of closed walls.
        Add the 42 pattern by setting these cells to visited.
        Carve corridors by opening one wall per cell, this creates a maze with
        only one solution (perfect maze).
        Add more loops and remove dead ends when the maze is in pacman mode.

        Returns
        -------
        Grid
            list[list[dict[str, Any]]]
            The maze that we just generated.
        """
        self.grid = create_grid(self.width, self.height) # nodig voor regenerate, maak verse grid
        self.pattern_cells = create_42(
            self.width, self.height, self.entry, self.exit_)

        carve_perfect_maze(
            self.grid, self.entry, self.random, self.pattern_cells)

        if not self.perfect:
            make_pacman_maze(self.grid, self.random, self.pattern_cells)

        return self.grid

    def solve(self) -> list[Position] | None:
        """Find the shortest path from entry to exit.

        Returns
        -------
        list[Position] or None
            The path or None when no path was found.
        """
        return solve(self.grid, self.entry, self.exit_)
