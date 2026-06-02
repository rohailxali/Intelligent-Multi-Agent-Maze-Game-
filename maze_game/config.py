# config.py
"""
Intelligent Multi-Agent Maze Game Configuration
University Semester Project - AI Lab
"""

# Maze Dimensions (Must be odd)
MAZE_WIDTH = 21
MAZE_HEIGHT = 21
CELL_SIZE = 28

# Game Rules
COIN_COUNT = 12
EXIT_UNLOCK_TURN = 15
SEED = 42

# Agent AI Defaults
MINIMAX_DEPTH = 4
USE_ALPHA_BETA = True
MONSTER_ALGO = "ASTAR" # "ASTAR" or "UCS"
MAZE_ALGO = "PRIM"    # "DFS", "BFS", or "PRIM"

# Evaluation Weights
WEIGHT_COIN = 15
WEIGHT_EXIT = 50
WEIGHT_MONSTER_PENALTY = 100
WEIGHT_DISTANCE_COIN = 2

# Persistence Paths
LOG_PATH = "experiments/results.json"
REPLAY_PATH = "experiments/replay.json"
