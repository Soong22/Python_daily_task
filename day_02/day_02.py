# 사용자 나이 입력받기
try:
    age = int(input("🧐 나이를 입력하세요: "))
except ValueError:
    print("숫자로 입력해주세요 !")
    exit()
    
# 성인/미성년자 판별하기
if age >= 20:
    print("🙆 당신은 성인 입니다 !")
else:
    print("👶 당신은 미성년자 입니다 !")
    