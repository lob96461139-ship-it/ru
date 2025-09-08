import argparse
import json
import os
from datetime import date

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
        if h["name"] == name:
            return h
    return None

def cmd_add(args):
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

def cmd_list(_args):
    habits = load_data()
    if not habits:
        print("아직 등록된 습관이 없습니다. 'add'로 추가하세요.")
        return
    today = str(date.today())
    print("== 습관 목록 ==")
    for h in habits:
        today_count = h.get("logs", {}).get(today, 0)
        total = sum(h.get("logs", {}).values()) if h.get("logs") else 0
        print(f"- {h['name']} | 목표/일: {h['goal_per_day']} | 오늘: {today_count} | 총 기록: {total}")

def cmd_log(args):
    habits = load_data()
    h = find_habit(habits, args.name)
    if not h:
        print(f"없는 습관입니다: {args.name}")
        return
    today = str(date.today())
    logs = h.setdefault("logs", {})
    logs[today] = logs.get(today, 0) + 1
    save_data(habits)
    print(f"기록 완료: {h['name']} → 오늘 {logs[today]}회")

def calc_streak(logs):
    """연속 성공일(스트릭) 계산"""
    if not logs:
        return 0
    today = date.today()
    streak = 0
    while True:
        day_str = str(today)
        if logs.get(day_str, 0) > 0:
            streak += 1
            today = today.fromordinal(today.toordinal() - 1)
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
        return
    logs = h.get("logs", {})
    days = args.days
    print(f"== {h['name']} 최근 {days}일 리포트 ==")

    success_days = 0
    if args.grid:
        # ✅ 그리드 뷰
        print(render_grid(logs, days))
        # 달성률 계산
        for i in range(days):
            d = date.fromordinal(date.today().toordinal() - days + 1 + i)
            if logs.get(str(d), 0) >= h["goal_per_day"]:
                success_days += 1
    else:
        # 기존 줄줄이 날짜 뷰
        for i in range(days, 0, -1):
            d = date.today().fromordinal(date.today().toordinal() - i + 1)
            count = logs.get(str(d), 0)
            ok = count >= h["goal_per_day"]
            if ok:
                success_days += 1
            mark = "✅" if ok else "—"
            print(f"{d}: {mark} ({count or 0}/{h['goal_per_day']})")
   
    rate = round((success_days / days) * 100)
    print(f"달성률: {success_days}/{days}일 ({rate}%)")

    streak = calc_streak(logs)
    print(f"연속 성공일: {streak}")

def build_parser():
    p = argparse.ArgumentParser(prog="habit", description="간단 습관 트래커")
    sub = p.add_subparsers(dest="cmd", required=True)

    pa = sub.add_parser("add", help="습관 추가")
    pa.add_argument("name", help="습관 이름")
    pa.add_argument("--goal", type=int, default=1, help="하루 목표 횟수 (기본 1)")
    pa.set_defaults(func=cmd_add)

    pl = sub.add_parser("list", help="습관 목록 보기")
    pl.set_defaults(func=cmd_list)

    plog = sub.add_parser("log", help="오늘 기록 1회 추가")
    plog.add_argument("name", help="습관 이름")
    plog.set_defaults(func=cmd_log)

    # ✅ report 서브커맨드 (add/list/log와 같은 레벨)
    pr = sub.add_parser("report", help="최근 N일 리포트")
    pr.add_argument("name", help="습관 이름")
    pr.add_argument("--days", type=int, default=7, help="며칠치 리포트 (기본 7)")
    pr.set_defaults(func=cmd_report)
    pr.add_argument("--grid", action="store_true", help="달력 느낌의 압축 뷰로 표시")

    return p

def main():
    parser = build_parser()
    args = parser.parse_args()
    args.func(args)

if __name__ == "__main__":
    main()
