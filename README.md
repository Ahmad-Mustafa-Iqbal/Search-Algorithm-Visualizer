# Search Algorithm Visualizer

A Python-based interactive visualizer for various Artificial Intelligence search algorithms. This tool allows you to visualize how different pathfinding algorithms work on a grid system using Pygame.

## Features

- **Interactive Grid**: Draw walls, set start/end points, and visualize the pathfinding process in real-time.
- **Multiple Algorithms**: Includes 8 different AI search algorithms.
- **User-Friendly Interface**: Main menu for algorithm selection and an instructions screen.
- **Weighted Nodes**: Support for weighted graphs (implied by UCS logic).

## Supported Algorithms

1.  **Breadth First Search (BFS)**: Guarantees the shortest path in an unweighted grid.
2.  **Depth First Search (DFS)**: Explores as far as possible along each branch before backtracking.
3.  **Iterative Deepening Search (IDS)**: Combines the depth-first search's space-efficiency and breadth-first search's completeness.
4.  **Uniform Cost Search (UCS)**: Explores paths in increasing order of cost (good for weighted graphs).
5.  **A* Search (A*)**: Uses heuristics to find the shortest path faster than UCS.
6.  **Hill Climbing**: A local search algorithm that continuously moves towards increasing value (heuristic).
7.  **Genetic Algorithm**: Population-based search heuristic inspired by natural evolution.
8.  **Constraint Satisfaction Problem (CSP)**: Demonstrates solving problems by satisfying constraints.

## Requirements

- Python 3.x
- Pygame

## Installation

1.  Clone the repository:
    ```bash
    git clone https://github.com/Ahmad-Mustafa-Iqbal/Search-Algorithm-Visualizer.git
    ```
2.  Navigate to the project directory:
    ```bash
    cd Search-Algorithm-Visualizer
    ```
3.  Install dependencies:
    ```bash
    pip install pygame
    ```

## How to Run

Run the `main.py` file to start the application:

```bash
python main.py
```

## Controls

### Mouse Controls
- **Left Click**: Place Start Node (Orange), End Node (Turquoise), or Barriers (Black).
- **Right Click**: Remove a node (reset to empty).
- **Middle Click**: Add Weight to a node (if supported by the algorithm).

### Keyboard Shortcuts
- **SPACE**: Run the selected algorithm.
- **C**: Clear the grid.
- **M**: Return to the Main Menu.
- **1-8**: Select algorithms directly:
    - `1`: BFS
    - `2`: DFS
    - `3`: IDS
    - `4`: UCS
    - `5`: A*
    - `6`: Hill Climbing
    - `7`: Genetic Algorithm
    - `8`: CSP

## Legend

- **Orange**: Start Node
- **Turquoise**: End Node
- **Black**: Barrier/Wall
- **Green**: Open Set (Nodes being considered)
- **Red**: Closed Set (Nodes already visited)
- **Purple**: Final Path
