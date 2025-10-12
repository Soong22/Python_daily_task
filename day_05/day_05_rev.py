# 문자열은 ValueError일 확률이 적으니, 그냥 input 받기
# .strip()을 추가해서 문자열 앞, 뒤 공백 제거
s = input("거꾸로 출력을 원하는 문자열을 입력해주세요: ").strip()

# 거꾸로, 공백 제거
ud = s[::-1].replace(" ", "")

print(ud)