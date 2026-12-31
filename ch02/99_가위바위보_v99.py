"""챕터 02 — 가위바위보 v99

실행: python 99_가위바위보_v99.py
"""

import random

손 = ["가위", "바위", "보"]

# TODO 1. 사용자의 손을 input() 으로 입력받는다 예외 처리를 한 후 손.index로 저장한다
나 = input("안 내면 진 거 가위 바위 보! : " ).strip()
나 = 손.index(나) if 나 in 손 else exit("응가")

# TODO 2. 컴퓨터의 손을 random.choice(손) 으로 고른 후 손.index로 저장한다
컴 = 손.index(random.choice(손))
# TODO 3. 무승부 → 패배 → 승리 순서로 판정해 출력한다
#         출력 예: 사용자 바위 · 컴퓨터 가위 → 승리
if 손[컴] == 손[나]:
    결과 = "무승부"
elif 손[컴-1] == 손[나]:
    결과 = "패배"
else:
    결과 = "승리"

print(f"사용자 {손[나]}, 컴퓨터 {손[컴]} -> {결과}") 