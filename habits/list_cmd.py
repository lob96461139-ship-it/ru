from datetime import date
from habits.utils import load_data

def cmd_list(_args):
    habits = load_data()
    if not habits:
        print("아직 등록된 습관이 없습니다. 'add'로 추가하세요.")
        return
    today = str(date.today())
    print("== 습관 목록 ==")
    for h in habits:
        logs = h.get("logs", {}) or {}
        today_count = logs.get(today, 0)
        total = sum(logs.values()) if logs else 0
        print(f"- {h['name']} | 목표/일: {h['goal_per_day']} | 오늘: {today_count} | 총 기록: {total}")
