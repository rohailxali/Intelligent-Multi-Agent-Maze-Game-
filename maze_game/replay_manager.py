# replay_manager.py
import json
import os
import config

class ReplayManager:
    """
    ReplayManager class for the Intelligent Multi-Agent Maze Game.
    Handles recording, saving, and loading game states for replays.
    """
    def __init__(self):
        self.history = []

    def record_state(self, state):
        """Records a snapshot of the current game state."""
        # state is expected to be a GameState object or its dict representation
        if hasattr(state, "to_dict"):
            self.history.append(state.to_dict())
        else:
            self.history.append(state)

    def save(self, path=config.REPLAY_PATH):
        """Saves the full game history to a JSON file."""
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, 'w') as f:
            json.dump(self.history, f, indent=4)

    def load(self, path=config.REPLAY_PATH) -> list:
        """Loads a game history from a JSON file."""
        if os.path.exists(path):
            with open(path, 'r') as f:
                self.history = json.load(f)
        return self.history

    def get_history(self):
        """Returns the recorded history."""
        return self.history
