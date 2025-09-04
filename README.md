# Maze BFS Visualizer

A **Python Pygame project** that lets you **build, edit, and solve mazes** interactively using the **Breadth-First Search (BFS) algorithm**.

---

## Features

- **Interactive Grid**:  
  - Left Click → Add walls  
  - Right Click → Remove walls  
  - First two right clicks → Set **Start** and **End** points  

- **Keyboard Controls**:  
  - `Q` → Quit  
  - `C` → Clear map  
  - `S` → Start BFS  
  - `D` → Cancel BFS  

- **BFS Visualization**: Shows visited cells, dead-end cells, and shortest path in real-time.  
- **Stats Display**: Execution time, checked cells, valid cells, and path length shown in terminal.  
- **Customizable Grid**: Change `cell_size` and screen dimensions to adjust maze size.

---

## Color Legend

- **Green** → Start cell  
- **Red** → End cell  
- **Gray** → Walls  
- **Blue** → BFS visited cells  
- **Yellow** → Shortest path  
- **Orange** → Dead-end cells  

---

## Installation

```bash
pip install pygame colorama
python maze_bfs_visualizer.py
```

---

## Notes

- Set **start** and **end** cells first before adding walls.  
- Visualization delay is adjustable (`time.sleep`) for faster or slower BFS animation.  
