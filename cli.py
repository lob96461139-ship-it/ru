import argparse
from habits.delete import cmd_delete
from habits.reset import cmd_reset
from habits.add import cmd_add
from habits.list_cmd import cmd_list
from habits.log import cmd_log
from habits.report import cmd_report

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

    pr = sub.add_parser("report", help="최근 N일 리포트")
    pr.add_argument("name", help="습관 이름")
    pr.add_argument("--days", type=int, default=7, help="며칠치 리포트 (기본 7)")
    pr.add_argument("--grid", action="store_true", help="달력 느낌의 압축 뷰로 표시")
    pr.set_defaults(func=cmd_report)

    preset = sub.add_parser("reset", help="습관 기록 초기화")
    preset.add_argument("name", help="습관 이름")
    preset.set_defaults(func=cmd_reset)

    pdel = sub.add_parser("delete", help="습관 삭제 (기록 포함)")
    pdel.add_argument("name", help="습관 이름")
    pdel.add_argument("-y", "--yes", action="store_true", help="확인 없이 바로 삭제")
    pdel.set_defaults(func=cmd_delete)

    return p

def main():
    parser = build_parser()
    args = parser.parse_args()
    args.func(args)

if __name__ == "__main__":
    main()
