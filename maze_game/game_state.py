# game_state.py
import copy
import config

class GameState:
    """
    GameState class for the Intelligent Multi-Agent Maze Game.
    Maintains the state of the maze, agents, coins, and scoring.
    Implements an immutable pattern for state updates.
    """
    def __init__(self, maze, human_pos, ai_pos, monster_pos, exits):
        self.maze = maze
        self.human_pos = human_pos
        self.ai_pos = ai_pos
        self.monster_pos = monster_pos
        self.human_score = 0
        self.ai_score = 0
        self.turn_count = 0
        self.exits = exits
        self.exits_locked = True
        self.coins = set()
        self.game_over = False
        self.winner = None

    def is_valid_move(self, pos, direction) -> bool:
        """Checks if a move in a given direction is valid from the current position."""
        r, c = pos
        dr, dc = 0, 0
        if direction == "UP": dr, dc = -1, 0
        elif direction == "DOWN": dr, dc = 1, 0
        elif direction == "LEFT": dr, dc = 0, -1
        elif direction == "RIGHT": dr, dc = 0, 1
        
        nr, nc = r + dr, c + dc
        
        if 0 <= nr < len(self.maze) and 0 <= nc < len(self.maze[0]):
            # Check if it's a wall
            if self.maze[nr][nc] == 1:
                return False
            # Check if it's a locked exit
            if (nr, nc) in self.exits and self.exits_locked:
                return False
            return True
        return False

    def apply_move(self, agent, direction) -> 'GameState':
        """Applies a move for a specific agent and returns a NEW GameState."""
        new_state = self.clone()
        
        pos = getattr(new_state, f"{agent}_pos")
        dr, dc = 0, 0
        if direction == "UP": dr, dc = -1, 0
        elif direction == "DOWN": dr, dc = 1, 0
        elif direction == "LEFT": dr, dc = 0, -1
        elif direction == "RIGHT": dr, dc = 0, 1
        
        new_pos = (pos[0] + dr, pos[1] + dc)
        setattr(new_state, f"{agent}_pos", new_pos)
        
        # Check for coin collection
        if agent in ["human", "ai"]:
            new_state.collect_coin(agent, new_pos)
            
        # Check for exit
        if not new_state.exits_locked and new_pos in new_state.exits:
            new_state.game_over = True
            new_state.winner = agent
            
        return new_state

    def collect_coin(self, agent, pos) -> int:
        """Collects a coin if present at the position and updates the agent's score."""
        if pos in self.coins:
            self.coins.remove(pos)
            points = 10 # Standard point value
            if agent == "human":
                self.human_score += points
            else:
                self.ai_score += points
            return points
        return 0

    def check_exit(self, agent, pos) -> bool:
        """Returns True if the agent has reached an unlocked exit."""
        return not self.exits_locked and pos in self.exits

    def unlock_exits(self):
        """Unlocks exits when the turn count reaches the threshold."""
        self.exits_locked = False

    def get_legal_moves(self, agent) -> list:
        """Returns a list of legal move directions for the specified agent."""
        pos = getattr(self, f"{agent}_pos")
        moves = []
        for direction in ["UP", "DOWN", "LEFT", "RIGHT"]:
            if self.is_valid_move(pos, direction):
                moves.append(direction)
        return moves

    def clone(self) -> 'GameState':
        """Returns a deep copy of the current GameState."""
        new_state = copy.copy(self)
        new_state.coins = copy.copy(self.coins)
        return new_state

    def evaluate(self) -> int:
        """Heuristic evaluation for Minimax: AI score - human score + proximity bonuses."""
        # 1. Score difference is the primary goal
        score = (self.ai_score - self.human_score) * config.WEIGHT_COIN
        
        # 2. Exit proximity (aggressive bonus if exits are unlocked)
        if not self.exits_locked:
            min_dist_exit = min(abs(self.ai_pos[0] - ex[0]) + abs(self.ai_pos[1] - ex[1]) for ex in self.exits)
            score += (30 - min_dist_exit) * config.WEIGHT_EXIT
            
        # 3. Monster distance penalty (critical safety)
        monster_dist = abs(self.ai_pos[0] - self.monster_pos[0]) + abs(self.ai_pos[1] - self.monster_pos[1])
        if monster_dist < 4:
            score -= (5 - monster_dist) * config.WEIGHT_MONSTER_PENALTY
            
        # 4. Proximity to coins (to keep the AI moving)
        if self.coins:
            min_dist_coin = min(abs(self.ai_pos[0] - c[0]) + abs(self.ai_pos[1] - c[1]) for c in self.coins)
            score += (20 - min_dist_coin) * config.WEIGHT_DISTANCE_COIN
            
        # 5. Trap detection: if trapped (no legal moves), heavy penalty
        if not self.get_legal_moves("ai"):
            score -= 1000
            
        return score

    def to_dict(self) -> dict:
        """Returns a dictionary representation of the state for logging/serialization."""
        return {
            "human_pos": self.human_pos,
            "ai_pos": self.ai_pos,
            "monster_pos": self.monster_pos,
            "human_score": self.human_score,
            "ai_score": self.ai_score,
            "turn_count": self.turn_count,
            "exits_locked": self.exits_locked,
            "coins": list(self.coins),
            "game_over": self.game_over,
            "winner": self.winner
        }
