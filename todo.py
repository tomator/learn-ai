import json
from pathlib import Path
path = Path(__file__).parent / "learned.json"
last_learned = []
try:
    with open(path, "r", encoding="utf-8") as f:
        last_learned = json.load(f)
        print("last learned: " + str(last_learned))
except FileNotFoundError:
    print("learned.json not found")
learned = []
while True:
    task = input("input what you learned today: ")
    if task == "over" or task == "":
        break
    learned.append(task)
print("today you have learned: " + str(learned))
learned = list(set(learned + last_learned))
with open(path, "w", encoding="utf-8") as f:
    json.dump(learned, f, ensure_ascii=False)
    print("learned saved to learned.json")
with open(path, "r", encoding="utf-8") as f:
    learned = json.load(f)
    print("learned loaded from learned.json")
    print("today you have learned: " + str(learned))