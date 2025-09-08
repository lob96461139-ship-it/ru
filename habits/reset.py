from habits.utils import load_data, save_data, find_habit

def cmd_reset(args):
    habits = load_data()
    h = find_habit(habits, args.name)
    if not h:
        print(f"없는 습관입니다: {args.name}")
        return
    h["logs"] = {}
    save_data(habits)
    print(f"습관 '{args.name}'의 기록이 초기화되었습니다.")