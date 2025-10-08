#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
daily_task.py — 4주 코딩 자립 루틴 (GPT 금지 모드)
사용법:
  $ python daily_task.py                 # 오늘 과제 표시 (처음 실행 시 오늘을 Day 1로 저장)
  $ python daily_task.py --show-plan     # 28일 전체 플랜 출력
  $ python daily_task.py --day 13        # 특정 Day 강제 표시
  $ python daily_task.py --reset 2025-10-08  # 시작일 재설정(YYYY-MM-DD)

상태 파일:
  같은 폴더의 '.coding_plan_state.json'에 start_date를 저장합니다.
"""
from __future__ import annotations
from pathlib import Path
from datetime import datetime, date
import json, sys, textwrap

STATE_FILE = Path(__file__).with_name(".coding_plan_state.json")

PLAN = {
  "1": {
    "week": "1주차",
    "topic": "입출력 기본",
    "task": "숫자 2개 입력받고 더하기/빼기 출력",
    "goal": "input(), print(), 변수 사용에 익숙해지기"
  },
  "2": {
    "week": "1주차",
    "topic": "조건문",
    "task": "사용자 나이를 입력받아 ‘성인/미성년자’ 출력",
    "goal": "if, else 문만 써서 조건 분기 이해"
  },
  "3": {
    "week": "1주차",
    "topic": "반복문",
    "task": "1~100 중 짝수의 합 구하기",
    "goal": "for, range() 감 익히기"
  },
  "4": {
    "week": "1주차",
    "topic": "리스트",
    "task": "입력받은 5개 점수의 평균 구하기",
    "goal": "리스트 생성, 반복 합산"
  },
  "5": {
    "week": "1주차",
    "topic": "문자열",
    "task": "문자열 거꾸로 출력, 공백 제거",
    "goal": "슬라이싱([::-1])과 문자열 메서드"
  },
  "6": {
    "week": "1주차",
    "topic": "함수",
    "task": "섭씨↔화씨 변환 함수 작성",
    "goal": "def, 매개변수/리턴값 감 익히기"
  },
  "7": {
    "week": "1주차",
    "topic": "정리",
    "task": "지금까지 만든 코드를 하나의 파일로 정리",
    "goal": "코드 실행 → 버그 수정 루틴 체득"
  },
  "8": {
    "week": "2주차",
    "topic": "딕셔너리",
    "task": "학생 이름→점수 딕셔너리 만들고 평균 계산",
    "goal": "dict, .items(), .values()"
  },
  "9": {
    "week": "2주차",
    "topic": "튜플 & 세트",
    "task": "중복 제거 + 불변 자료형 비교 실습",
    "goal": "tuple vs set 차이 이해"
  },
  "10": {
    "week": "2주차",
    "topic": "파일 입출력",
    "task": "텍스트 파일에서 단어 수 세기",
    "goal": "open(), read(), split()"
  },
  "11": {
    "week": "2주차",
    "topic": "예외처리",
    "task": "숫자만 받는 입력 프로그램 (잘못된 입력 메시지)",
    "goal": "try, except 기본"
  },
  "12": {
    "week": "2주차",
    "topic": "리스트 응용",
    "task": "최대/최소 찾기, 정렬 직접 구현",
    "goal": "max|min|sort 원리"
  },
  "13": {
    "week": "2주차",
    "topic": "함수 리팩토링",
    "task": "중복 코드를 함수로 묶기",
    "goal": "재사용성·가독성 향상"
  },
  "14": {
    "week": "2주차",
    "topic": "주간 종합",
    "task": "점수 파일 읽어서 성적 평균 출력 프로그램 완성",
    "goal": "흐름 제어 정리"
  },
  "15": {
    "week": "3주차",
    "topic": "계산기 1단계",
    "task": "+,-,*,/ 선택 계산기",
    "goal": "함수 분기 구조"
  },
  "16": {
    "week": "3주차",
    "topic": "계산기 2단계",
    "task": "0으로 나눌 때 예외처리",
    "goal": "try 응용"
  },
  "17": {
    "week": "3주차",
    "topic": "메모장 1단계",
    "task": "입력을 파일로 저장하기",
    "goal": "write() 사용"
  },
  "18": {
    "week": "3주차",
    "topic": "메모장 2단계",
    "task": "저장된 파일 불러오기",
    "goal": "read() 사용"
  },
  "19": {
    "week": "3주차",
    "topic": "퀴즈게임 1단계",
    "task": "랜덤 문제/점수 시스템",
    "goal": "random, 조건 분기"
  },
  "20": {
    "week": "3주차",
    "topic": "퀴즈게임 2단계",
    "task": "파일에서 문제 불러오기",
    "goal": "데이터-로직 분리"
  },
  "21": {
    "week": "3주차",
    "topic": "주간 종합",
    "task": "계산기/메모장/퀴즈 중 1개 리팩토링",
    "goal": "구조적 사고 정리"
  },
  "22": {
    "week": "4주차",
    "topic": "아이디어 정하기",
    "task": "만들고 싶은 프로그램 주제 1개 선정",
    "goal": "주제 자유(일정관리, 단어장 등)"
  },
  "23": {
    "week": "4주차",
    "topic": "요구사항 정리",
    "task": "기능 목록 & 입력/출력 정의",
    "goal": "설계 문서화 습관"
  },
  "24": {
    "week": "4주차",
    "topic": "데이터 설계",
    "task": "변수/파일/함수 구성 구체화",
    "goal": "로직 설계 감각"
  },
  "25": {
    "week": "4주차",
    "topic": "1차 구현",
    "task": "핵심 기능만 작동하게 만들기(MVP)",
    "goal": "최소 기능 완성"
  },
  "26": {
    "week": "4주차",
    "topic": "디버깅 & 개선",
    "task": "오류 잡기, 예외처리 추가",
    "goal": "디버깅 근육 강화"
  },
  "27": {
    "week": "4주차",
    "topic": "UI 개선",
    "task": "출력 포맷 정리, 사용자 메시지 개선",
    "goal": "UX 감각 추가"
  },
  "28": {
    "week": "4주차",
    "topic": "발표/정리",
    "task": "코드+사용법+회고 정리",
    "goal": "‘혼자 만든 첫 프로그램’ 완성"
  }
}

def load_state() -> dict:
    if STATE_FILE.exists():
        try:
            return json.loads(STATE_FILE.read_text(encoding="utf-8"))
        except Exception:
            pass
    return {}

def save_state(state: dict) -> None:
    STATE_FILE.write_text(json.dumps(state, ensure_ascii=False, indent=2), encoding="utf-8")

def parse_date(s: str) -> date:
    return datetime.strptime(s, "%Y-%m-%d").date()

def compute_day(today: date, start: date) -> int:
    # 1-based day index, cycles every 28 days
    diff = (today - start).days + 1
    if diff <= 0:
        diff = 1
    # cycle 1..28
    d = ((diff - 1) % 28) + 1
    return d

def show_plan() -> None:
    print("📅 4주(28일) 코딩 자립 플랜\n")
    for d in range(1, 29):
        p = PLAN[d]
        print(f"Day {d:>2} | {p['week']} | {p['topic']}")
        print(f"  과제: {p['task']}")
        print(f"  목표: {p['goal']}\n")

def show_day(d: int, today: date, start: date) -> None:
    p = PLAN.get(str(d))
    if not p:
        print(f"유효하지 않은 Day: {d} (1~28)")
        sys.exit(1)

    cycle_num = ((today - start).days // 28) + 1 if start <= today else 1
    head = f"🧠 오늘의 과제 — Day {d} (Cycle {cycle_num})"
    line = "─" * len(head.encode('utf-8'))
    print(head)
    print(line)
    print(f"주차: {p['week']}  |  주제: {p['topic']}")
    print(f"과제: {p['task']}")
    print(f"목표: {p['goal']}")
    print("\n✅ 규칙(필수):")
    print("- ChatGPT는 ‘검토자’로만 사용 (코드 작성은 직접)")
    print("- 오늘 만든 코드는 같은 폴더에 저장 (파일명: day_{:02d}.py)".format(d))
    print("- 끝나면 5줄 회고를 day_{:02d}_retrospective.txt 로 작성".format(d))
    print("\n⏱ 권장 루틴: 코딩 45분 + 복기 15분")
    print("화이팅! 💪")

def main(argv: list[str]) -> None:
    args = argv[1:]
    state = load_state()
    today = date.today()

    # arg handling
    if "--show-plan" in args:
        show_plan()
        return

    if "--reset" in args:
        i = args.index("--reset")
        try:
            start_str = args[i+1]
        except IndexError:
            print("사용법: --reset YYYY-MM-DD")
            sys.exit(1)
        start_date = parse_date(start_str)
        state["start_date"] = start_date.isoformat()
        save_state(state)
        print(f"시작일을 {start_date.isoformat()} 로 재설정했습니다.")
        return

    # ensure start_date
    if "start_date" not in state:
        state["start_date"] = today.isoformat()
        save_state(state)
        first = True
    else:
        first = False

    start_date = parse_date(state["start_date"])

    # day override
    if "--day" in args:
        i = args.index("--day")
        try:
            d = int(args[i+1])
        except Exception:
            print("사용법: --day N  (1~28)")
            sys.exit(1)
        show_day(d, today, start_date)
        return

    # today
    d = compute_day(today, start_date)
    if first:
        print(f"처음 실행을 감지했습니다. 오늘({today.isoformat()})을 Day 1의 시작일로 저장했어요.")
        print("다음 실행부터는 자동으로 Day가 계산됩니다.\n")
    show_day(d, today, start_date)

if __name__ == "__main__":
    main(sys.argv)
