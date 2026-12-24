# Folder Tree Visualizer

Draws a folder's structure as a graph. The script walks the current directory using breadth-first search (BFS) and plots it with NetworkX and Matplotlib.

![Folder graph](screenshot.png)

## How it works

1. Start at the current working directory.
2. Take the next folder from the list.
3. Add an edge from that folder to each file and subfolder inside it.
4. Add the subfolders to the list, and repeat until it is empty.

Each node is identified by its full path, so files with the same name (such as several `main` files) stay separate. Only the short name is shown as the label.

## Requirements

- Python 3
- NetworkX
- Matplotlib

```bash
python -m pip install networkx matplotlib
```

## Usage

Go to the folder you want to visualize and run the script:

```bash
python path/to/bfs.py
```

A window opens with the graph. Once you close it, the script prints the names of all the files it found.

## Note

Hidden folders such as `.git` are included, so a Git repository will show many internal files.