# mazegen

Reusable maze generator and solver.

Recursive backtracking waarom?
Eerst perfect maze, pop alle cellen 1x

A* waarom? heel efficient

Buitenste readme:
output display 

## Basic example

```python
from mazegen import MazeGenerator

maze = MazeGenerator(width=20, height=15, entry=(0, 0), exit=(19, 14))
maze.generate()
print(maze.solve())
```

## Custom parameters

| parameter | type | default | meaning |
|---|---|---|---|
| `width`, `height` | int | required | size in cells |
| `entry`, `exit` | (int, int) | required | (x, y) coordinates, must differ |
| `perfect` | bool | `False` | `True`: one path only. `False`: loops, few dead ends |
| `seed` | int or None | `None` | same seed gives the same maze |

## Accessing the result

- `maze.grid[y][x]["walls"]` is a dict `{"N": bool, "E": bool, "S": bool, "W": bool}`
  where `True` means the wall is closed. `maze.get_cell(x, y)` returns the same cell.
- `maze.solve()` returns the shortest path as a list of `(x, y)` from entry to exit
  (or `None`).
- `maze.pattern_cells` is the set of cells forming the "42".

## License

- we added a MIT license, so anyone may use, copy, modify or distribute the code
as long as they keep notice of copyright
