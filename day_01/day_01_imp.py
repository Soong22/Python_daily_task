# try-except로 입력 에러 방지
try:
    num1 = int(input("1️⃣  첫 번째 숫자: "))
    num2 = int(input("2️⃣  두 번째 숫자: "))
except ValueError:
    print("❌ 숫자를 입력해야 합니다!")
    exit()


mode = input("✅ 더하기 혹은 빼기를 고르세요.\n(1: 더하기, 2: 빼기)")


# if문 깔끔한 구조
if mode == '1':
    res = num1 + num2
    # 출력 가독성 업그레이드
    print(f"🙋 {num1} + {num2} = {res}")
elif mode == '2':
    # 절댓값 사용
    res = abs(num1 - num2)
    print(f"🙋 |{num1} - {num2}| = {res}")
else:
    print(f"⚠️ 잘못된 선택입니다. 1 또는 2를 입력하세요.")
