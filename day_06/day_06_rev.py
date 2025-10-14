# 섭씨 to 화씨
def c_to_f(C):
    F = C * 1.8 + 32
    return F

# 화씨 to 섭씨
def f_to_c(F):
    C = (F - 32) / 1.8
    return C


# 섭씨 or 화씨 입력받기
mode = input("섭씨: C, 화씨: F  ").upper()


# 섭씨일 경우
if mode == 'C':
    try:
        temp = int(input("온도를 입력해주세요: "))
    except ValueError:
        print("숫자를 입력해주세요 !")
        exit()
        
    print(f"섭씨 {temp}의 화씨 온도는 {c_to_f(temp):.2f} 입니다 !")
    
# 화씨일 경우
elif mode == 'F':
    try:
        temp = int(input("온도를 입력해주세요: "))
    except ValueError:
        print("숫자를 입력해주세요 !")
        exit()
        
    print(f"화씨 {temp}의 섭씨 온도는 {f_to_c(temp):.2f} 입니다 !")
    

else:
    print("C 혹은 F를 입력해주세요 !")
