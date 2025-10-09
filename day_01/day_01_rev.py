# 숫자 입력받기
try:
    num1 = int(input("1️⃣  첫 번째 숫자: "))
    num2 = int(input("1️⃣  두 번째 숫자: "))
except ValueError:
    print("❌ 숫자를 입력하세요 !!")
    exit() # 에러 시 프로그램 종료
    
# 더하기 혹은 빼기 입력받기
mode = input("🧐 더하기 혹은 빼기를 입력하세요 (1: 더하기, 2: 빼기)")

# 더하기
if mode == "1":
    res = num1 + num2
    print(f"🙋 {num1} + {num2} = {res}")
    
# 빼기
elif mode == "2":
    res = abs(num1 - num2)
    print(f"🙋 |{num1} - {num2}| = {res}")
    
# 예외
else:
    print("⚠️ 1 또는 2를 입력하세요 !!")
