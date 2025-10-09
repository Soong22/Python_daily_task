# 나이 입력받기
try:
    age = int(input("당신의 나이는? "))
except ValueError:
    print("❌ 숫자를 입력해주세요 !")
    exit()
    
# (심화) 연령대 별로 분류하기
if age < 13:
    print("👶 당신은 어린이 입니다 !")
elif age < 20:
    print("👧 당신은 청소년 입니다 !")
elif age < 65:
    print("👨 당신은 성인 입니다 !")
else:
    print("👵 당신은 노년층 입니다 !")