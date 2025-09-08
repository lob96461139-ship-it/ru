from datetime import date
from habits.utils import load_data, save_data, find_habit, habit_names, suggest_name

def cmd_log(args):
    habits = load_data()
    h = find_habit(habits, args.name)
    if not h:
        print(f"없는 습관입니다: {args.name}")
        maybe = suggest_name(habits, args.name)
        if maybe:
            print(f"혹시 이걸 의미했나요? → {maybe}")
        names = habit_names(habits)
        if names:
            print("현재 등록된 습관:", ", ".join(names))
        print("👉 새로 추가하려면: python cli.py add [이름] --goal 1")
        print("👉 목록을 보려면:   python cli.py list")
        return

    today = str(date.today())
    logs = h.setdefault("logs", {})
    logs[today] = logs.get(today, 0) + 1
    save_data(habits)
    print(f"기록 완료: {h['name']} → 오늘 {logs[today]}회")
