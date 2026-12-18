# 🗂️ Directory Explorer

A fun implementation of file traversal using DFS in Python.A tiny Python playground for exploring folders with the `os` module.
It builds a small practice directory, then walks through it in two different ways, so you can see how DFS-style traversal compares with `os.walk()`.

No external libraries needed, just plain Python. 🐍

## 📁 What's inside

| File | What it does |
|---|---|
| `make_dirs.py` | Creates a small test tree: 4 folders (`dir1` to `dir4`) and 8 little text files. `dir3` is left empty on purpose. 🕳️ |
| `dfs_run.py` | Explores the directory with a hand-written **depth-first search**, printing the files and folders it finds. |
| `walk.py` | Does the same job with the built-in **`os.walk()`**, for comparison. |

## 🌳 The practice tree

After running `make_dirs.py`, you get:

```
project/
├── file1
├── file2
├── dir1/
│   ├── file3
│   └── file4
├── dir2/
│   ├── file5
│   └── file6
├── dir3/          (empty)
└── dir4/
    ├── file7
    └── file8
```

## 🚀 How to run it

1. Clone this repo and open a terminal in the project folder.
2. Build the practice tree:
   ```
   python make_dirs.py
   ```
3. Explore it with DFS:
   ```
   python dfs_run.py
   ```
4. Explore it with `os.walk()`:
   ```
   python walk.py
   ```

## 👀 What you'll see

`os.walk()` gives you three things at every step: the current folder, the folders inside it, and the files inside it. For this project, it looks like this:

```
project
['dir1', 'dir2', 'dir3', 'dir4']
['dfs_run.py', 'file1', 'file2', 'make_dirs.py', 'walk.py']
project\dir1
[]
['file3', 'file4']
...
```

Notice that `dir3` shows up with empty lists, since there is nothing inside it.



## ⚠️ A word of warning

Don't point the DFS at a huge folder like `C:\Users\<you>` or `C:\`. Folders like `AppData` hold hundreds of thousands of cache files, and the scan can run for a very long time. Test on this small project first. 😅

## 💡 Ideas for next time

- Count the files and folders instead of printing every one.
- Skip certain folders (like `AppData`).To note all the python files,store the content,use gemini api to generate summary and store summaries in a separate directory.
- Show the folder tree with indentation.
- Handle permission errors gracefully with `try/except`.

