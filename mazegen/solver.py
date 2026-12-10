"""Find the shortest path by using the A* search algorithm.
"""


import heapq
from .grid import Grid, Position


DIRECTIONS = {
    "N": (0, -1),  # rows are counted top to bottom, so north is y - 1
    "E": (1, 0),
    "S": (0, 1),
    "W": (-1, 0),
}
"""Directions represented as steps (in x and y).
"""


def solve(grid: Grid, entry: Position, exit_: Position) -> list[Position] | None:
    """Find the shortest path by looking at the f-values of cells.

    Parameters
    ----------
    grid : Grid
        list[list[dict[str, Any]]]
        Needed to gather positions and wall information of cells.

    entry : Position
        tuple[int, int]
        The starting position of the maze.

    exit_ : Position
        tuple[int, int]
        THe final destination of the maze.

    Returns
    -------
    list[Position] or None
        list[tuple[int, int]] or None
        The shortest path (in coordinates) or None if no path is found.

    Notes
    -----
    The f-value is:
        the g-value (amount of cells already traveled) +
        the h-value (amount of cells to the exit, ignoring the walls)

    Move through the maze by jumping to the cell with the lowest f-value.
    This ensures that when we find a solution, it will be the shortest one.
    Add the f-values of the neighbours of this cell to a list that keeps track
    of cells and their f-values.
    Every time you jump to the cell with the lowest f-value, remove this new
    current cell from the list, we don't need to go back there as we already
    added the f-values of its neighbours.

    A dict with cell positions and their g-values is made.
    It keeps track of the g-values to calculate the f-values.

    We keep track of the path by creating a dict that stores where each cell
    came from.
    """

    height = len(grid)
    width = len(grid[0])

    def heuristic(position: Position) -> int:
        """Calculate the Manhattan distance (h-value) of a cell.

        The h-value is the expected remaining distance to the exit.
        This is the amount of cells of the shortest path to the exit when there
        wouldn't be any walls.

        Parameters
        ----------
        position : Position
            tuple[int, int]
            The coordinates of the current cell.

        Returns
        -------
        int
            The h-value of the current cell.
        """
        return (abs(position[0]) - abs(exit_[0])) + (abs(position[1]) -
                abs(exit_[1]))

    # rename, f-values?
    open_list: list[tuple[int, Position]] = [] # list[(f-waarde, (x,y)]
    heapq.heappush(open_list, (heuristic(entry), entry)) # g=0, dus h + 0 = f
    g_values: dict[Position, int] = {entry: 0}
    came_from: dict[Position, Position | None] = {entry: None}

    while open_list:
        _, current = heapq.heappop(open_list) # kleinste uit list is nu current
    # _ = priority = index (niet nodig)
        if current == exit_:
            path: list[Position] = []
            node: Position | None = current
            while node is not None:
                path.append(node)
                node = came_from[node]
            path.reverse() # came_from is path in reverse dus draai om
            return path

        x, y = current
        for direction, (dx, dy) in DIRECTIONS.items(): # items() haalt element uit dict, dus check alle 4 directions, 1 per loop
            neighbour = (x + dx, y + dy)

            if not (0 <= neighbour[0] < width and 0 <= neighbour[1] < height):
                continue # buiten grid check
            if grid[y][x]["walls"][direction]:
                continue # open/dichte muur check

            tentative_g = g_values[current] + 1 # nieuwe g waarde = altijd +1
            if neighbour not in g_values or tentative_g < g_values[neighbour]:
    # check zijn we hier al geweest? welke g waarde was het laagst?
    # als neighbour nog niet bezocht if of deze g-waarde is lager dan de vorige
                g_values[neighbour] = tentative_g #zet g-waarde bij neighbour
                came_from[neighbour] = current # houdt path bij
                f_value = tentative_g + heuristic(neighbour)
                heapq.heappush(open_list, (f_value, neighbour)) # zet f waarde in lijst met coordinaat

    return None
