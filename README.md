# mazegen

Reusable maze generator and solver.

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

We added a MIT license, so anyone may use, copy, modify or distribute the code
as long as they keep notice of copyright.

```MIT License

Copyright (c) 2026 <Maria (magroot) & Bente (bede-kon)>

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.```
