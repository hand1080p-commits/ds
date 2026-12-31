"""
과제1_매표기.py
"""

text = "어서오세요 한빛 시네마 입니다"
costTOage = {"영유아": 0, "어린이": 7000, "청소년": 9000, "일반": 12000, "경로": 6000}

age = "0"
starttime = "0"

print(text)

while type(age) == str:
    age = input("\n관람하시는 분의 나이를 입력해 주십시오: ").strip()
    if not age.isdigit or int(age) > 120: 
        print(f"입력오류: {age!r} 나이는 0 ~ 120 사이의 정수로 입력해 주십시오")
    else: 
        age = int(age)

while type(starttime) == str:
    starttime = input("\n관람하시는 영화의 상영 시작 시각을 입력해주십시오 예시)0900 : ").strip()
    if not starttime.isdigit():
        print(f"입력오류: {starttime!r} | 상영 시작 시간은 4자리 숫자 형태로 입력해주십시오")
    else:
        starttime = int(starttime)
        hour = int(starttime/100)
        minute = starttime%100
        if int(starttime) / 100 > 23 or int(starttime) % 100 > 59:
            print(f"범위오류: {hour:02d}:{minute:02d} | 상영 시작 시간은 00:00 ~ 23:59 이내로 입력해 주십시오")
            starttime = "0"
        

agetype = "영유아" if age < 7 else "어린이" if age < 13 else "청소년" if age < 19 else "일반" if age < 65 else "경로"
jojo = hour < 9 or (hour == 9 and minute == 0)
discountcost = int(costTOage[agetype]/5)
 
print("=" * 30)
print(f"{'한빛시네마입장권':^30}")
print(f"{'관람객':<11}: {agetype} ({age}세)")
print(f"{'상영 시각':<10}: {hour:02d}:{minute:02d}")
print(f"{'기본 요금':<10}: {costTOage[agetype]:,}원")
print(f"{'조조 할인':<10}: -{discountcost:,}원" if jojo else f"{'조조 할인':<10}: 해당 없음")
print("-" * 30)
print(f"{'결제 금액':<10}: {costTOage[agetype] - discountcost}원")
print("=" * 30)
