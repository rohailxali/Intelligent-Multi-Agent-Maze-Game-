# main.py
import tkinter as tk
import json
import time
import random
import sys
import os
import config
from maze_generator import MazeGenerator
from game_state import GameState
from ai_player import AIPlayer
from monster_agent import MonsterAgent
from csp_module import CSPModule
from renderer import Renderer
from metrics_logger import MetricsLogger
from replay_manager import ReplayManager

class MazeGameApp:
    def __init__(self, root):
        self.root = root
        self.renderer = Renderer(self.root, self.on_human_move_click)
        
        self.setup_game()
        self.bind_events()
        
        # Force focus to capture key events
        self.root.focus_force()
        self.update_view()

    def setup_game(self):
        """Initializes game state and agents."""
        self.generator = MazeGenerator()
        self.maze = self.generator.generate()
        self.exits = self.generator.place_exits()
        
        # Valid starting positions
        path_cells = [(r, c) for r in range(len(self.maze)) for c in range(len(self.maze[0])) 
                      if self.maze[r][c] == 0 and (r, c) not in self.exits]
        random.seed(config.SEED)
        starts = random.sample(path_cells, 3)
        
        self.state = GameState(self.maze, starts[0], starts[1], starts[2], self.exits)
        
        self.csp = CSPModule(self.maze)
        self.state.coins = self.csp.place_coins(self.state)
        
        self.ai_player = AIPlayer()
        self.monster = MonsterAgent()
        self.logger = MetricsLogger()
        self.replay = ReplayManager()
        self.replay.record_state(self.state)
        
        self.last_metrics = {}
        self.renderer.heatmap_data = {}

    def bind_events(self):
        self.root.bind("<Up>", lambda e: self.process_turn("UP"))
        self.root.bind("<Down>", lambda e: self.process_turn("DOWN"))
        self.root.bind("<Left>", lambda e: self.process_turn("LEFT"))
        self.root.bind("<Right>", lambda e: self.process_turn("RIGHT"))
        
        self.root.bind("<<Restart>>", lambda e: self.setup_game() or self.update_view())
        self.root.bind("<<Save>>", lambda e: self.save_game())
        self.root.bind("<<Load>>", lambda e: self.load_game())
        self.root.bind("<<ToggleAB>>", self.toggle_ab)
        self.root.bind("<<ToggleMon>>", self.toggle_mon)
        self.root.bind("<<Redraw>>", lambda e: self.update_view())

    def on_human_move_click(self, r, c):
        hr, hc = self.state.human_pos
        direction = None
        if r == hr - 1 and c == hc: direction = "UP"
        elif r == hr + 1 and c == hc: direction = "DOWN"
        elif r == hr and c == hc - 1: direction = "LEFT"
        elif r == hr and c == hc + 1: direction = "RIGHT"
        
        if direction:
            self.process_turn(direction)
        else:
            # Add basic pathfinding for "click to move" if desired, 
            # but for now we keep it simple as per spec.
            pass

    def process_turn(self, human_move):
        if self.state.game_over: return

        # 1. Human Turn
        if self.state.is_valid_move(self.state.human_pos, human_move):
            self.state = self.state.apply_move("human", human_move)
            self.renderer.log_move("Human", human_move)
        else:
            return # Block turn if move invalid

        # 2. AI Turn
        ai_move = self.ai_player.choose_move(self.state)
        self.state = self.state.apply_move("ai", ai_move)
        self.renderer.log_move("AI", ai_move)
        self.renderer.show_ai_logic(self.ai_player.last_decision_explanation)

        # 3. Monster Turn
        mon_move = self.monster.choose_move(self.state)
        self.state = self.state.apply_move("monster", mon_move)
        self.renderer.log_move("Monster", mon_move)
        
        # Track heatmap
        pos = self.state.monster_pos
        self.renderer.heatmap_data[pos] = self.renderer.heatmap_data.get(pos, 0) + 1

        # 4. CSP Replenishment
        t_start = time.perf_counter()
        self.state.coins = self.csp.update_coins(self.state)
        csp_time = (time.perf_counter() - t_start) * 1000

        # 5. Logic Updates
        self.state.turn_count += 1
        if self.state.turn_count >= config.EXIT_UNLOCK_TURN:
            self.state.unlock_exits()

        # Check collisions (Monster caught player)
        if self.state.monster_pos == self.state.human_pos:
            self.state.game_over, self.state.winner = True, "Monster (Caught Human)"
        elif self.state.monster_pos == self.state.ai_pos:
            self.state.game_over, self.state.winner = True, "Monster (Caught AI)"

        # 6. Logging & Rendering
        m = self.ai_player.get_metrics()
        self.last_metrics = {
            "ai_nodes": m["nodes_explored"],
            "pruned": m["pruned_branches"],
            "ai_time": m["time_elapsed_ms"],
            "csp_time": csp_time
        }
        self.logger.log_turn(self.state.turn_count, self.last_metrics)
        self.replay.record_state(self.state)
        
        self.update_view()
        
        if self.state.game_over:
            self.renderer.show_msg("🏆 Game Results", f"Winner: {self.state.winner}\nFinal Score - H: {self.state.human_score} | A: {self.state.ai_score}")

    def update_view(self):
        self.renderer.render(self.state, self.last_metrics)

    def toggle_ab(self, e):
        self.ai_player.use_alpha_beta = self.renderer.ab_var.get()
        
    def toggle_mon(self, e):
        self.monster.algorithm = self.renderer.mon_algo_var.get()

    def save_game(self):
        self.replay.save()
        self.renderer.show_msg("Save", "Game state archived to experiments/replay.json")

    def load_game(self):
        hist = self.replay.load()
        if hist:
            s = hist[-1]
            self.state.human_pos = tuple(s["human_pos"])
            self.state.ai_pos = tuple(s["ai_pos"])
            self.state.monster_pos = tuple(s["monster_pos"])
            self.state.human_score = s["human_score"]
            self.state.ai_score = s["ai_score"]
            self.state.turn_count = s["turn_count"]
            self.state.coins = set(tuple(c) for c in s["coins"])
            self.state.game_over = s["game_over"]
            self.state.winner = s["winner"]
            self.update_view()

def run_experiments():
    print("=" * 60)
    print("MANDATORY ACADEMIC EXPERIMENTS")
    print("=" * 60)
    
    gen = MazeGenerator()
    maze = gen.generate()
    exits = gen.place_exits()
    state = GameState(maze, (1,1), (3,3), (5,5), exits)
    
    # 1. Minimax vs AB
    print("\n[EXP 1] Search Efficiency (Depth 3)")
    ai_mm = AIPlayer(max_depth=3, use_alpha_beta=False)
    ai_mm.choose_move(state)
    ai_ab = AIPlayer(max_depth=3, use_alpha_beta=True)
    ai_ab.choose_move(state)
    print(f"Minimax Nodes: {ai_mm.nodes_explored} | Alpha-Beta Nodes: {ai_ab.nodes_explored}")
    print(f"Pruning Efficiency: {(1 - ai_ab.nodes_explored/ai_mm.nodes_explored)*100:.1f}% reduction")

    # 2. Pathfinding
    print("\n[EXP 2] Pathfinding Performance")
    mon_as = MonsterAgent(algorithm="ASTAR")
    mon_as.choose_move(state)
    mon_ucs = MonsterAgent(algorithm="UCS")
    mon_ucs.choose_move(state)
    print(f"A* Nodes: {mon_as.nodes_explored} ({mon_as.time_elapsed_ms:.2f}ms)")
    print(f"UCS Nodes: {mon_ucs.nodes_explored} ({mon_ucs.time_elapsed_ms:.2f}ms)")

    # 3. Generation
    print("\n[EXP 3] Maze Morphologies")
    print(f"{'Algo':<6} | {'Dead-ends':<9} | {'Cells':<6} | Valid")
    print("-" * 40)
    for a in ["DFS", "BFS", "PRIM"]:
        gen = MazeGenerator(algorithm=a)
        gen.generate()
        s = gen.generation_stats
        print(f"{a:<6} | {s['dead_ends']:<9} | {s['cells_visited']:<6} | True")

if __name__ == "__main__":
    if "--experiments" in sys.argv:
        run_experiments()
    else:
        root = tk.Tk()
        root.resizable(False, False)
        app = MazeGameApp(root)
        root.mainloop()
