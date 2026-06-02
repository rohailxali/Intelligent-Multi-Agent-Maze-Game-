import os
import tkinter as tk
from tkinter import ttk, messagebox
from PIL import Image, ImageDraw, ImageTk
import config

class Renderer:
    """
    Renderer class for the Intelligent Multi-Agent Maze Game.
    Handles the visual representation using PIL and Tkinter.
    """
    def __init__(self, root, on_human_move):
        self.root = root
        self.root.title("Intelligent Multi-Agent Maze Game")
        self.on_human_move = on_human_move
        self.cell_size = config.CELL_SIZE
        
        self.show_heatmap = False
        self.heatmap_data = {}
        
        self.setup_ui()
        self.load_resources()

    def setup_ui(self):
        """Sets up the Tkinter layout with grid for precision."""
        self.main_frame = ttk.Frame(self.root, padding="5")
        self.main_frame.grid(row=0, column=0, sticky="nsew")
        
        # Canvas Container
        self.canvas_frame = ttk.Frame(self.main_frame)
        self.canvas_frame.grid(row=0, column=0, sticky="nsew")
        
        self.canvas = tk.Canvas(self.canvas_frame, bg="#1a1a1a", highlightthickness=1, highlightbackground="#333")
        self.canvas.pack(padx=5, pady=5)
        self.canvas.bind("<Button-1>", self.handle_click)

        # Right Side: Dashboard Container
        self.dash_container = ttk.Frame(self.main_frame, width=320)
        self.dash_container.grid(row=0, column=1, sticky="ns", padx=5)
        
        # HUD
        self.hud_frame = ttk.LabelFrame(self.dash_container, text="📊 Live Game Stats", padding="10")
        self.hud_frame.pack(fill=tk.X, pady=5)
        
        self.turn_label = ttk.Label(self.hud_frame, text="Turn: 0", font=("Segoe UI", 10, "bold"))
        self.turn_label.pack(anchor=tk.W)
        self.score_label = ttk.Label(self.hud_frame, text="Scores: H:0 | A:0", font=("Segoe UI", 10))
        self.score_label.pack(anchor=tk.W)
        self.exit_label = ttk.Label(self.hud_frame, text="Exits: LOCKED", foreground="#ff4444", font=("Segoe UI", 10, "bold"))
        self.exit_label.pack(anchor=tk.W)

        # AI Explanation
        self.ai_frame = ttk.LabelFrame(self.dash_container, text="🧠 AI Decision Logic", padding="10")
        self.ai_frame.pack(fill=tk.BOTH, expand=True, pady=5)
        self.ai_text = tk.Text(self.ai_frame, height=6, width=38, wrap=tk.WORD, font=("Consolas", 9), bg="#f8f9fa")
        self.ai_text.pack(fill=tk.BOTH, expand=True)

        # Move History
        self.hist_frame = ttk.LabelFrame(self.dash_container, text="📜 Move History", padding="10")
        self.hist_frame.pack(fill=tk.X, pady=5)
        self.hist_list = tk.Listbox(self.hist_frame, height=4, font=("Consolas", 9))
        self.hist_list.pack(fill=tk.X)

        # Metrics Dashboard
        self.metrics_frame = ttk.LabelFrame(self.dash_container, text="⚡ Performance Analytics", padding="10")
        self.metrics_frame.pack(fill=tk.X, pady=5)
        self.metrics_label = ttk.Label(self.metrics_frame, text="Nodes: -- | Time: --", font=("Consolas", 9))
        self.metrics_label.pack(anchor=tk.W)

        # Algorithm Toggles
        self.algo_frame = ttk.LabelFrame(self.dash_container, text="⚙️ Configuration", padding="10")
        self.algo_frame.pack(fill=tk.X, pady=5)
        
        self.ab_var = tk.BooleanVar(value=config.USE_ALPHA_BETA)
        self.cb_ab = ttk.Checkbutton(self.algo_frame, text="Enable Alpha-Beta Pruning", variable=self.ab_var, command=self.on_toggle_ab)
        self.cb_ab.pack(anchor=tk.W)
        
        ttk.Label(self.algo_frame, text="Monster AI:").pack(side=tk.LEFT)
        self.mon_algo_var = tk.StringVar(value=config.MONSTER_ALGO)
        self.cb_mon = ttk.Combobox(self.algo_frame, textvariable=self.mon_algo_var, values=["ASTAR", "UCS"], state="readonly", width=8)
        self.cb_mon.pack(side=tk.LEFT, padx=5)
        self.cb_mon.bind("<<ComboboxSelected>>", self.on_mon_algo_change)

        # Controls
        self.btn_frame = ttk.Frame(self.dash_container, padding="5")
        self.btn_frame.pack(fill=tk.X, pady=5)
        
        style = ttk.Style()
        style.configure("Action.TButton", font=("Segoe UI", 9, "bold"))
        
        self.btn_restart = ttk.Button(self.btn_frame, text="RESTART GAME", style="Action.TButton", command=lambda: self.root.event_generate("<<Restart>>"))
        self.btn_restart.grid(row=0, column=0, columnspan=2, sticky="ew", pady=2)
        
        self.btn_heatmap = ttk.Button(self.btn_frame, text="Toggle Heatmap", command=self.toggle_heatmap)
        self.btn_heatmap.grid(row=1, column=0, sticky="ew", pady=2, padx=1)
        
        self.btn_save = ttk.Button(self.btn_frame, text="Save State", command=lambda: self.root.event_generate("<<Save>>"))
        self.btn_save.grid(row=1, column=1, sticky="ew", pady=2, padx=1)
        
        self.btn_load = ttk.Button(self.btn_frame, text="Load Last Save", command=lambda: self.root.event_generate("<<Load>>"))
        self.btn_load.grid(row=2, column=0, columnspan=2, sticky="ew", pady=2)

        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)

    def load_resources(self):
        """Setup colors and visual tokens."""
        self.colors = {
            "wall": "#2c3e50",
            "path": "#ecf0f1",
            "coin": "#f1c40f",
            "human": "#3498db",
            "ai": "#9b59b6",
            "monster": "#e74c3c",
            "exit_l": "#c0392b",
            "exit_u": "#27ae60"
        }

    def draw_maze(self, state):
        self.canvas.delete("all")
        rows, cols = len(state.maze), len(state.maze[0])
        self.canvas.config(width=cols * self.cell_size, height=rows * self.cell_size)
        
        for r in range(rows):
            for c in range(cols):
                x1, y1 = c * self.cell_size, r * self.cell_size
                x2, y2 = x1 + self.cell_size, y1 + self.cell_size
                
                if state.maze[r][c] == 1:
                    self.canvas.create_rectangle(x1, y1, x2, y2, fill=self.colors["wall"], outline="#1a1a1a")
                else:
                    color = self.colors["path"]
                    if self.show_heatmap:
                        freq = self.heatmap_data.get((r, c), 0)
                        if freq > 0:
                            alpha = min(255, freq * 40)
                            color = f"#{255:02x}{255-alpha:02x}{255-alpha:02x}" # Reddish heatmap
                    self.canvas.create_rectangle(x1, y1, x2, y2, fill=color, outline="#dcdde1")
                
                if (r, c) in state.exits:
                    color = self.colors["exit_l"] if state.exits_locked else self.colors["exit_u"]
                    self.canvas.create_rectangle(x1+2, y1+2, x2-2, y2-2, fill=color, outline="white", width=2)
                    self.canvas.create_text((x1+x2)/2, (y1+y2)/2, text="EXIT", fill="white", font=("Arial", 7, "bold"))

    def draw_coins(self, state):
        for r, c in state.coins:
            x_mid, y_mid = c * self.cell_size + self.cell_size // 2, r * self.cell_size + self.cell_size // 2
            rad = self.cell_size // 4
            self.canvas.create_oval(x_mid - rad, y_mid - rad, x_mid + rad, y_mid + rad, fill=self.colors["coin"], outline="#d4ac0d", width=1)

    def draw_agents(self, state):
        # Draw Monster
        mr, mc = state.monster_pos
        self.draw_agent_token(mr, mc, self.colors["monster"], "M")
        
        # Draw AI
        ar, ac = state.ai_pos
        self.draw_agent_token(ar, ac, self.colors["ai"], "A")
        
        # Draw Human
        hr, hc = state.human_pos
        self.draw_agent_token(hr, hc, self.colors["human"], "H")

    def draw_agent_token(self, r, c, color, label):
        x1, y1 = c * self.cell_size + 4, r * self.cell_size + 4
        x2, y2 = x1 + self.cell_size - 8, y1 + self.cell_size - 8
        self.canvas.create_oval(x1, y1, x2, y2, fill=color, outline="white", width=2)
        self.canvas.create_text((x1+x2)/2, (y1+y2)/2, text=label, fill="white", font=("Segoe UI", 9, "bold"))

    def update_hud(self, state, metrics=None):
        self.turn_label.config(text=f"Turn: {state.turn_count}")
        self.score_label.config(text=f"Scores: Human: {state.human_score} | AI: {state.ai_score}")
        if state.exits_locked:
            self.exit_label.config(text="🚪 Exits: LOCKED", foreground="#c0392b")
        else:
            self.exit_label.config(text="🔓 Exits: UNLOCKED", foreground="#27ae60")
        
        if metrics:
            self.metrics_label.config(text=f"Nodes: {metrics.get('ai_nodes', 0)} | AB-Pruned: {metrics.get('pruned', 0)}\nLatency: {metrics.get('ai_time', 0):.2f}ms")

    def log_move(self, agent, move):
        self.hist_list.insert(0, f"Turn {self.hist_list.size()//3 + 1}: {agent} -> {move}")
        if self.hist_list.size() > 50: self.hist_list.delete(50, tk.END)

    def on_toggle_ab(self): self.root.event_generate("<<ToggleAB>>")
    def on_mon_algo_change(self, e): self.root.event_generate("<<ToggleMon>>")
    def toggle_heatmap(self):
        self.show_heatmap = not self.show_heatmap
        self.root.event_generate("<<Redraw>>")

    def handle_click(self, event):
        c, r = event.x // self.cell_size, event.y // self.cell_size
        self.on_human_move(r, c)

    def render(self, state, metrics=None):
        self.draw_maze(state)
        self.draw_coins(state)
        self.draw_agents(state)
        self.update_hud(state, metrics)
        self.root.update()

    def show_ai_logic(self, text):
        self.ai_text.delete(1.0, tk.END)
        self.ai_text.insert(tk.END, text)

    def show_msg(self, title, msg): messagebox.showinfo(title, msg)
