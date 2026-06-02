# ai_player.py
import time
import math
import config
from game_state import GameState

class AIPlayer:
    """
    AIPlayer class for the Intelligent Multi-Agent Maze Game.
    Implements Minimax with optional Alpha-Beta pruning.
    """
    def __init__(self, max_depth=config.MINIMAX_DEPTH, use_alpha_beta=config.USE_ALPHA_BETA):
        self.max_depth = max_depth
        self.use_alpha_beta = use_alpha_beta
        self.nodes_explored = 0
        self.time_elapsed_ms = 0.0
        self.last_decision_explanation = ""
        self.pruned_branches = 0

    def choose_move(self, state: GameState) -> str:
        """Main entry point, chooses between pure Minimax and Alpha-Beta."""
        self.nodes_explored = 0
        self.pruned_branches = 0
        start_time = time.perf_counter()
        
        move, score = self.get_best_move(state)
        
        self.time_elapsed_ms = (time.perf_counter() - start_time) * 1000
        self.last_decision_explanation = self.explain_decision(move, score)
        return move

    def get_best_move(self, state: GameState) -> tuple:
        """Evaluates all legal moves and returns the best one."""
        legal_moves = state.get_legal_moves("ai")
        if not legal_moves:
            return "UP", 0 # Should not happen unless trapped
            
        best_move = legal_moves[0]
        
        if self.use_alpha_beta:
            best_val = -math.inf
            for move in legal_moves:
                val = self.alpha_beta(state.apply_move("ai", move), self.max_depth - 1, -math.inf, math.inf, False)
                if val > best_val:
                    best_val = val
                    best_move = move
            return best_move, best_val
        else:
            best_val = -math.inf
            for move in legal_moves:
                val = self.minimax(state.apply_move("ai", move), self.max_depth - 1, False)
                if val > best_val:
                    best_val = val
                    best_move = move
            return best_move, best_val

    def minimax(self, state: GameState, depth: int, is_maximizing: bool) -> int:
        """Recursive depth-limited Minimax algorithm."""
        self.nodes_explored += 1
        
        if depth == 0 or state.game_over:
            return state.evaluate()
            
        if is_maximizing:
            max_eval = -math.inf
            for move in state.get_legal_moves("ai"):
                eval = self.minimax(state.apply_move("ai", move), depth - 1, False)
                max_eval = max(max_eval, eval)
            return max_eval
        else:
            min_eval = math.inf
            for move in state.get_legal_moves("human"):
                eval = self.minimax(state.apply_move("human", move), depth - 1, True)
                min_eval = min(min_eval, eval)
            return min_eval

    def alpha_beta(self, state: GameState, depth: int, alpha: float, beta: float, is_maximizing: bool) -> int:
        """Minimax algorithm with Alpha-Beta pruning."""
        self.nodes_explored += 1
        
        if depth == 0 or state.game_over:
            return state.evaluate()
            
        if is_maximizing:
            max_eval = -math.inf
            for move in state.get_legal_moves("ai"):
                eval = self.alpha_beta(state.apply_move("ai", move), depth - 1, alpha, beta, False)
                max_eval = max(max_eval, eval)
                alpha = max(alpha, eval)
                if beta <= alpha:
                    self.pruned_branches += 1
                    break
            return max_eval
        else:
            min_eval = math.inf
            for move in state.get_legal_moves("human"):
                eval = self.alpha_beta(state.apply_move("human", move), depth - 1, alpha, beta, True)
                min_eval = min(min_eval, eval)
                beta = min(beta, eval)
                if beta <= alpha:
                    self.pruned_branches += 1
                    break
            return min_eval

    def explain_decision(self, move, score) -> str:
        """Provides a human-readable explanation of the move decision."""
        explanation = f"At depth {self.max_depth}, evaluated {self.nodes_explored} nodes. "
        explanation += f"Chose {move} with score {score}. "
        if self.use_alpha_beta:
            explanation += f"Pruned {self.pruned_branches} branches."
        return explanation

    def get_metrics(self) -> dict:
        """Returns node exploration and performance metrics."""
        return {
            "nodes_explored": self.nodes_explored,
            "time_elapsed_ms": self.time_elapsed_ms,
            "pruned_branches": self.pruned_branches
        }
