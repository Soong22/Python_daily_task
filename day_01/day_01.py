print("1️⃣  첫 번째 숫자를 입력하세요.: ")
num1 = int(input())
print("")

print("2️⃣  두 번째 숫자를 입력하세요.: ")
num2 = int(input())
print("")

print("✅ 더하기 혹은 빼기를 고르세요.")
print("(1: 더하기, 2: 빼기)")
mode = input()
print("")

if mode == '1':
    res = num1 + num2
    print("🙋", num1, " + ", num2, " = ", res)
else:
    if num1 > num2:
        res = num1 - num2
        print("🙋", num1, " - ", num2, " = ", res)
    else:
        res = num2 - num1
        print("🙋", num2, " - ", num1, " = ", res)
