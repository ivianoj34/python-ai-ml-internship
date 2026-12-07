import json
from pathlib import Path

def load_history(filename):
    path = Path(filename)
    try:
        with path.open("r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        print("Warning: chat history JSON is corrupted. Starting fresh.")
        return []

def save_history(history, filename):
    with open(filename, "w", encoding="utf-8") as file:
        json.dump(history, file, indent=4)
