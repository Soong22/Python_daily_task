사용 방법 (로컬에서도 동일):
1) 터미널에서:
   python daily_task.py

2) 첫 실행 시, 오늘 날짜를 시작일로 저장하고 Day 1로 간주합니다.
   시작일을 바꾸려면:
   python daily_task.py --reset 2025-10-08

3) 전체 28일 플랜을 보려면:
   python daily_task.py --show-plan

4) 특정 Day 미션을 보려면:
   python daily_task.py --day 13

상태 파일은 스크립트와 같은 폴더의 .coding_plan_state.json 입니다.