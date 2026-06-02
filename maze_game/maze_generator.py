# maze_generator.py
import random
import time
from collections import deque
import config

class MazeGenerator:
    """
    MazeGenerator class for the Intelligent Multi-Agent Maze Game.
    Generates perfect mazes using DFS, BFS, or Prim's algorithm.
    """
    def __init__(self, width=config.MAZE_WIDTH, height=config.MAZE_HEIGHT, seed=config.SEED, algorithm=config.MAZE_ALGO):
        self.width = width if width % 2 == 1 else width + 1
        self.height = height if height % 2 == 1 else height + 1
        self.seed = seed
        self.algorithm = algorithm.upper()
        self.grid = [[1 for _ in range(self.width)] for _ in range(self.height)]
        self.generation_stats = {
            "time_ms": 0.0,
            "cells_visited": 0,
            "dead_ends": 0,
            "backtracks": 0
        }
        random.seed(self.seed)

    def generate(self) -> list:
        start_time = time.perf_counter()
        
        if self.algorithm == "DFS":
            self.generate_dfs()
        elif self.algorithm == "BFS":
            self.generate_bfs()
        else:
            self.generate_prim()

        self._compute_stats()
        self.generation_stats["time_ms"] = (time.perf_counter() - start_time) * 1000
        return self.grid

    def generate_dfs(self):
        stack = [(1, 1)]
        self.grid[1][1] = 0
        visited = {(1, 1)}
        while stack:
            r, c = stack[-1]
            neighbors = []
            for dr, dc in [(-2, 0), (2, 0), (0, -2), (0, 2)]:
                nr, nc = r + dr, c + dc
                if 1 <= nr < self.height - 1 and 1 <= nc < self.width - 1 and (nr, nc) not in visited:
                    neighbors.append((nr, nc))
            if neighbors:
                nr, nc = random.choice(neighbors)
                self.grid[(r + nr) // 2][(c + nc) // 2] = 0
                self.grid[nr][nc] = 0
                visited.add((nr, nc))
                stack.append((nr, nc))
            else:
                stack.pop()
                self.generation_stats["backtracks"] += 1

    def generate_bfs(self):
        queue = deque([(1, 1)])
        self.grid[1][1] = 0
        visited = {(1, 1)}
        while queue:
            r, c = queue.popleft()
            neighbors = []
            for dr, dc in [(-2, 0), (2, 0), (0, -2), (0, 2)]:
                nr, nc = r + dr, c + dc
                if 1 <= nr < self.height - 1 and 1 <= nc < self.width - 1 and (nr, nc) not in visited:
                    neighbors.append((nr, nc))
            random.shuffle(neighbors)
            for nr, nc in neighbors:
                if (nr, nc) not in visited:
                    self.grid[(r + nr) // 2][(c + nc) // 2] = 0
                    self.grid[nr][nc] = 0
                    visited.add((nr, nc))
                    queue.append((nr, nc))

    def generate_prim(self):
        walls = []
        self.grid[1][1] = 0
        visited = {(1, 1)}
        for dr, dc in [(-2, 0), (2, 0), (0, -2), (0, 2)]:
            nr, nc = 1 + dr, 1 + dc
            if 1 <= nr < self.height - 1 and 1 <= nc < self.width - 1:
                walls.append((1, 1, nr, nc))
        while walls:
            wr, wc, nr, nc = random.choice(walls)
            walls.remove((wr, wc, nr, nc))
            if (nr, nc) not in visited:
                self.grid[(wr + nr) // 2][(wc + nc) // 2] = 0
                self.grid[nr][nc] = 0
                visited.add((nr, nc))
                for dr, dc in [(-2, 0), (2, 0), (0, -2), (0, 2)]:
                    nnr, nnc = nr + dr, nc + dc
                    if 1 <= nnr < self.height - 1 and 1 <= nnc < self.width - 1 and (nnr, nnc) not in visited:
                        walls.append((nr, nc, nnr, nnc))

    def _compute_stats(self):
        self.generation_stats["cells_visited"] = sum(row.count(0) for row in self.grid)
        self.generation_stats["dead_ends"] = 0
        for r in range(1, self.height - 1):
            for c in range(1, self.width - 1):
                if self.grid[r][c] == 0:
                    neighbors = sum(1 for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)] if self.grid[r+dr][c+dc] == 0)
                    if neighbors == 1: self.generation_stats["dead_ends"] += 1

    def place_exits(self, commit=True) -> list:
        exits = []
        for c in range(1, self.width - 1):
            if self.grid[1][c] == 0: exits.append((0, c))
            if self.grid[self.height - 2][c] == 0: exits.append((self.height - 1, c))
        for r in range(1, self.height - 1):
            if self.grid[r][1] == 0: exits.append((r, 0))
            if self.grid[r][self.width - 2] == 0: exits.append((r, self.width - 1))
        random.shuffle(exits)
        chosen = exits[:2]
        if commit:
            for r, c in chosen: self.grid[r][c] = 0
        return chosen
