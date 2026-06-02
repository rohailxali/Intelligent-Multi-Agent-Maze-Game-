# metrics_logger.py
import json
import os
import config

class MetricsLogger:
    """
    MetricsLogger class for the Intelligent Multi-Agent Maze Game.
    Logs and summarizes runtime analytics of the agents.
    """
    def __init__(self):
        self.history = []

    def log_turn(self, turn: int, metrics: dict):
        """Logs the metrics for a specific turn."""
        self.history.append({
            "turn": turn,
            "metrics": metrics
        })

    def save_to_json(self, path=config.LOG_PATH):
        """Saves the logged history to a JSON file."""
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, 'w') as f:
            json.dump(self.history, f, indent=4)

    def load_from_json(self, path=config.LOG_PATH) -> list:
        """Loads logged history from a JSON file."""
        if os.path.exists(path):
            with open(path, 'r') as f:
                self.history = json.load(f)
        return self.history

    def summarize(self) -> dict:
        """Computes averages and summary statistics from the logged history."""
        if not self.history:
            return {}
        
        summary = {
            "avg_ai_nodes": 0,
            "avg_ai_time": 0,
            "avg_monster_nodes": 0,
            "avg_monster_time": 0,
            "avg_csp_time": 0,
            "total_turns": len(self.history)
        }
        
        for record in self.history:
            m = record["metrics"]
            summary["avg_ai_nodes"] += m.get("ai_nodes", 0)
            summary["avg_ai_time"] += m.get("ai_time", 0)
            summary["avg_monster_nodes"] += m.get("monster_nodes", 0)
            summary["avg_monster_time"] += m.get("monster_time", 0)
            summary["avg_csp_time"] += m.get("csp_time", 0)
            
        count = len(self.history)
        for key in summary:
            if key != "total_turns":
                summary[key] /= count
                
        return summary
