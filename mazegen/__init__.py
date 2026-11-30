"""Let Python treat the current directory as a package by including this file.

The package being a class that can create a reusable maze generator.
When using the generator, Python runs __innit__.py the first time you import
something from the mazegen folder.

Having __all__ set to `MazeGenerator` makes it so that you can use the class
like this:
    "from mazegen import MazeGenerator"
instead of this:
    "from mazegen.maze_generator import MazeGenerator"
"""


from .maze_generator import MazeGenerator

__all__ = ["MazeGenerator"]


# door deze file toe te voegen aan folder geef je aan dat de folder een package
# is, from mazegen import .. ipv from mazegen.maze_generator import ...
