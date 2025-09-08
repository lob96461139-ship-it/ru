from datetime import date
from habits.utils import load_data, save_data, find_habit

def cmd_add(args):

    if args.goal < 1:
       print("⚠️ 목표 횟수는 1 이상이어야 합니다.")
       return
   
    habits = load_data()
    if find_habit(habits, args.name):
        print(f"이미 존재하는 습관입니다: {args.name}")
        return
    habit = {
        "name": args.name,
        "goal_per_day": args.goal,
        "logs": {},                # 예: {"2025-09-07": 1}
        "created_at": str(date.today())
    }
    habits.append(habit)
    save_data(habits)
    print(f"추가 완료: {args.name} (목표/일: {args.goal})")
    