from datetime import date
from habits.utils import load_data, find_habit, habit_names, suggest_name

def calc_streak(logs):
    """연속 성공일(스트릭) 계산"""
    if not logs:
        return 0
    d = date.today()
    streak = 0
    while True:
        day_str = str(d)
        if logs.get(day_str, 0) > 0:
            streak += 1
            d = date.fromordinal(d.toordinal() - 1)
        else:
            break
    return streak

def render_grid(logs, days):
    """최근 days일을 7일씩 끊어 ✅/— 로 그리드 출력"""
    lines = []
    today_ord = date.today().toordinal()
    start_ord = today_ord - days + 1
    row = []
    for i in range(days):
        d = date.fromordinal(start_ord + i)
        mark = "✅" if logs.get(str(d), 0) > 0 else "—"
        row.append(mark)
        if len(row) == 7:
            lines.append(" ".join(row))
            row = []
    if row:
        lines.append(" ".join(row))
    return "\n".join(lines)

def cmd_report(args):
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

    logs = h.get("logs", {}) or {}
    days = args.days
    print(f"== {h['name']} 최근 {days}일 리포트 ==")

    success_days = 0
    if args.grid:
        print(render_grid(logs, days))
        for i in range(days):
            d = date.fromordinal(date.today().toordinal() - days + 1 + i)
            if logs.get(str(d), 0) >= h["goal_per_day"]:
                success_days += 1
    else:
        for i in range(days, 0, -1):
            d = date.fromordinal(date.today().toordinal() - i + 1)
            count = logs.get(str(d), 0)
            ok = count >= h["goal_per_day"]
            if ok:
                success_days += 1
            mark = "✅" if ok else "—"
            print(f"{d}: {mark} ({count or 0}/{h['goal_per_day']})")

    rate = round((success_days / days) * 100) if days > 0 else 0
    print(f"달성률: {success_days}/{days}일 ({rate}%)")

    streak = calc_streak(logs)
    print(f"연속 성공일: {streak}")
