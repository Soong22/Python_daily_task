temp = 0

# 섭씨 -> 화씨
def c_to_f(C):
    F = C * 1.8 + 32
    return F

# 화씨 -> 섭씨
def f_to_c(F):
    C = (C - 32) / 1.8
    return C


# 화씨 혹은 섭씨 입력받기
mode = input("섭씨: C, 화씨: F  ").upper() # 소문자 -> 대문자


# 섭씨 to 화씨
if mode == 'C':
    try:
        temp = int(input("섭씨 온도를 입력해주세요: "))
    except ValueError:
        print("숫자를 입력해주세요 !")
        exit
    
    print(f"섭씨 {temp}°C → 화씨 {c_to_f(temp):.2f}°F")
        
# 화씨 to 섭씨
elif mode == 'F':
    try:
        temp = int(input("화씨 온도를 입력해주세요: "))
    except ValueError:
        print("숫자를 입력해주세요 !")
        exit()
        
    print(f"화씨 {temp}°F → 섭씨 {f_to_c(temp):.2f}°C")
    
else:
    print("C 혹은 F를 입력해주세요 !")
    
    