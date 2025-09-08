import json
import os

DATA_FILE = "habits.json"

def load_data():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return []

def save_data(habits):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(habits, f, ensure_ascii=False, indent=2)

def find_habit(habits, name):
    for h in habits:
        if h.get("name") == name:
            return h
    return None

from difflib import get_close_matches

def habit_names(habits):
    return [h.get("name", "") for h in habits]

def suggest_name(habits, target):
    names = habit_names(habits)
    matches = get_close_matches(target, names, n=1, cutoff=0.6)
    return matches[0] if matches else None
