from habits.utils import load_data, save_data, find_habit, habit_names

def cmd_delete(args):
    habits = load_data()
    h = find_habit(habits, args.name)
    if not h:
        print(f"없는 습관입니다: {args.name}")
        names = habit_names(habits)
        if names:
            print("현재 등록된 습관:", ", ".join(names))
        print("👉 새로 추가: python cli.py add [이름] --goal 1")
        return

    if not args.yes:
        print(f"정말 삭제할까요? '{args.name}' (기록 포함)  취소하려면 Ctrl+C")
        # 간단 확인 입력 받기
        choice = input("삭제하려면 'yes' 입력: ").strip().lower()
        if choice != "yes":
            print("삭제를 취소했습니다.")
            return

    habits = [x for x in habits if x.get("name") != args.name]
    save_data(habits)
    print(f"삭제 완료: {args.name} (모든 기록 포함)")
