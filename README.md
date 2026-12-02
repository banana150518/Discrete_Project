# Discrete_Project - CSS113 Graph Algorithms

A command-line Python application for loading undirected weighted graphs from text files and running graph algorithms: DFS, BFS, Dijkstra, Prim, and Kruskal.

## Project Structure
* `graph.py`: Undirected weighted graph data structure (`Adjacency List` and `Edge List`) and input file parser.
* `traversal.py`: Depth-First Search (`DFS`) and Breadth-First Search (`BFS`) implementations.
* `main.py`: CLI entry point supporting both interactive menu mode and command-line arguments.
* `input_sample.txt`: Sample graph input file.
* `concepts/`: Concept notes explaining the graph data structures and implemented algorithms.

## Requirements
* Python 3.8 or higher (uses Python Standard Library only; no external dependencies required).

## Usage

### 1. Interactive Menu Mode
```bash
python main.py
```
Enter the path to a graph file when prompted, then choose an option from the menu (`0`-`5`).

### 2. Command-Line Arguments Mode
```bash
# Run both DFS and BFS starting from vertex 0
python main.py input_sample.txt --algo dfs_bfs --start 0

# Run DFS or BFS individually
python main.py input_sample.txt --algo dfs --start 0
python main.py input_sample.txt --algo bfs --start 0

# Run Dijkstra (shortest path from 0 to 4)
python main.py input_sample.txt --algo dijkstra --start 0 --end 4

# Run Prim starting from vertex 0
python main.py input_sample.txt --algo prim --start 0

# Run Kruskal
python main.py input_sample.txt --algo kruskal
```

## Input File Format (`.txt`)
```text
N M
u1 v1 w1
...
uM vM wM
```
* `N`: Number of vertices (indexed `0` to `N - 1`)
* `M`: Number of edges
* `u v w`: Undirected edge between vertices `u` and `v` with weight `w` (no self-loops or duplicate edges)
