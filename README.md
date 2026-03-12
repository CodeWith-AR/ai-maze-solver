# Maze Solver (AIOEL)

This small Python project demonstrates three common graph search algorithms (BFS, DFS, and A*) by solving a maze defined in `maze.txt`.

## Project Structure

- `main.py` – Reads the maze, locates start (`S`) and goal (`G`) positions, and runs each algorithm to compare steps, visited nodes, and runtime.
- `maze.txt` – A simple text representation of the maze. Walls are `#`, open spaces are `.`, start is `S`, and goal is `G`.
- `.venv/` – (optional) Python virtual environment directory. Should be ignored by Git.
- `.idea/` – IDE configuration directory (PyCharm/IntelliJ). Should be ignored by Git.

## Usage

1. Create a Python virtual environment and activate it:
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate
   ```

2. (Optional) Install any dependencies if you extend the project. Currently it uses only the Python standard library.

3. Run the script:
   ```powershell
   python main.py
   ```

   The program will print the maze, the start/goal coordinates, and a comparison of the three search algorithms.

4. Modify `maze.txt` to try different maze layouts. Make sure the maze is rectangular and surrounded by walls.

## GitHub Setup

When pushing to GitHub, add the following `.gitignore` to exclude environment and IDE files:

```
# Python
__pycache__/
*.py[cod]
*.pyo
.venv/

# IDE
.idea/

# OS
.DS_Store
Thumbs.db
```

Initialize the repo and push (see previous instructions).

## Notes

- Algorithms return both the path and number of visited nodes; if no path is found the step count is zero.
- Maze parsing is simple and may not handle malformed files.

Feel free to extend the code with visualization, additional search strategies, or interactive input!
