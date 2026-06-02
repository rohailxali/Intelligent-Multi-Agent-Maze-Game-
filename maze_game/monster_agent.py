# monster_agent.py
import heapq
import time
import config
from game_state import GameState

class MonsterAgent:
    """
    MonsterAgent class for the Intelligent Multi-Agent Maze Game.
    Pursues the higher-scoring player using A* or UCS.
    """
    def __init__(self, algorithm=config.MONSTER_ALGO):
        self.algorithm = algorithm.upper()
        self.path = []
        self.nodes_explored = 0
        self.time_elapsed_ms = 0.0

    def choose_move(self, state: GameState) -> str:
        """Determines the next move by finding a path to the target player."""
        start_time = time.perf_counter()
        self.nodes_explored = 0
        
        target_pos = self.get_target(state)
        start_pos = state.monster_pos
        
        if self.algorithm == "ASTAR":
            self.path = self.astar(start_pos, target_pos, state.maze)
        else:
            self.path = self.ucs(start_pos, target_pos, state.maze)
            
        self.time_elapsed_ms = (time.perf_counter() - start_time) * 1000
        
        if len(self.path) > 1:
            next_step = self.path[1]
            dr = next_step[0] - start_pos[0]
            dc = next_step[1] - start_pos[1]
            
            if dr == -1: return "UP"
            if dr == 1: return "DOWN"
            if dc == -1: return "LEFT"
            if dc == 1: return "RIGHT"
            
        return "UP" # Default if no path (should be handled by random fallback in game loop if necessary)

    def astar(self, start, goal, grid) -> list:
        """A* algorithm with Manhattan distance heuristic."""
        queue = [(0 + self.heuristic(start, goal), 0, start, [start])]
        visited = {start: 0}
        
        while queue:
            f, g, current, path = heapq.heappop(queue)
            self.nodes_explored += 1
            
            if current == goal:
                return path
            
            for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                nr, nc = current[0] + dr, current[1] + dc
                if 0 <= nr < len(grid) and 0 <= nc < len(grid[0]) and grid[nr][nc] == 0:
                    new_g = g + 1
                    if (nr, nc) not in visited or new_g < visited[(nr, nc)]:
                        visited[(nr, nc)] = new_g
                        priority = new_g + self.heuristic((nr, nc), goal)
                        heapq.heappush(queue, (priority, new_g, (nr, nc), path + [(nr, nc)]))
        return []

    def ucs(self, start, goal, grid) -> list:
        """Uniform Cost Search (Dijkstra) with uniform cost per step."""
        queue = [(0, start, [start])]
        visited = {start: 0}
        
        while queue:
            g, current, path = heapq.heappop(queue)
            self.nodes_explored += 1
            
            if current == goal:
                return path
            
            for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                nr, nc = current[0] + dr, current[1] + dc
                if 0 <= nr < len(grid) and 0 <= nc < len(grid[0]) and grid[nr][nc] == 0:
                    new_g = g + 1
                    if (nr, nc) not in visited or new_g < visited[(nr, nc)]:
                        visited[(nr, nc)] = new_g
                        heapq.heappush(queue, (new_g, (nr, nc), path + [(nr, nc)]))
        return []

    def get_target(self, state: GameState) -> tuple:
        """Targets the higher-scoring player, or the human if scores are equal."""
        if state.ai_score > state.human_score:
            return state.ai_pos
        else:
            return state.human_pos

    def heuristic(self, a, b) -> int:
        """Manhattan distance heuristic."""
        return abs(a[0] - b[0]) + abs(a[1] - b[1])

    def get_metrics(self) -> dict:
        """Returns search and performance metrics."""
        return {
            "nodes_explored": self.nodes_explored,
            "time_elapsed_ms": self.time_elapsed_ms,
            "path_length": len(self.path)
        }
