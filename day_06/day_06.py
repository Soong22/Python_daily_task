temp = 0

# 섭씨(C) -> 화씨(F)
def c_to_f(C):
    F = C * 1.8 + 32
    return F

# 화씨(F) -> 섭씨(C)
def f_to_c(F):
    C = (F -32) / 1.8
    return C
    
    
# 화씨 혹은 섭씨 입력받기
mode = input("섭씨: C, 화씨: F ")


# 섭씨 to 화씨
if mode == 'C':
    # 온도 입력받기
    try:
        temp = int(input("온도를 입력해주세요 !"))
    except ValueError:
        print("숫자를 입력해주세요 !")
        exit()
        
    print(f"섭씨 {temp}를 화씨로 변환하면 {c_to_f(temp)}입니다.")
    
# 화시 to 섭씨
elif mode == 'F':
    # 온도 입력받기
    try:
        temp = int(input("온도를 입력해주세요 !"))
    except ValueError:
        print("숫자를 입력해주세요 !")
        exit()
        
    print(f"화씨 {temp}를 섭씨로 변환하면 {f_to_c(temp)}입니다.")
    
else:
    print("C 혹은 F를 입력해주세요 !")