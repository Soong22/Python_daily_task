try:
    age = int(input("나이를 입력해주세요: "))
except ValueError:
    print("숫자를 입력해주세요 !")
    exit()
    
if age < 13:
    print("당신은 어린이입니다.")
elif age < 20:
    print("당신은 청소년입니다.")
elif age < 65:
    print("당신은 성인입니다.")
else:
    print("당신은 노년층입니다.")