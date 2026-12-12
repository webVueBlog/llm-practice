import json
import sys
from pathlib import Path

source = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("rooms.json")
rooms = json.loads(source.read_text(encoding="utf-8-sig"))
storage = {}
skipped = 0
for room in rooms:
    key = "room:" + room["id"]
    if key in storage:
        print("跳过重复键", key)
        skipped += 1
        continue
    storage[key] = json.dumps(room, ensure_ascii=False)

print(f"读入 {len(rooms)} 条，存入 {len(storage)} 条，跳过 {skipped} 条")
for key, value in storage.items():
    print(key, json.loads(value)["name"])
