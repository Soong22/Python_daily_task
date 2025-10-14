import sys

# 1일차: 숫자 2개 입력받고 더하기/빼기 출력
def Day_1() -> None:
    try:
        num1 = int(input("첫 번째 숫자를 입력해주세요: "))
        num2 = int(input("두 번째 숫자를 입력해주세요: "))
    except ValueError:
        print("숫자를 입력해주세요 !")
        exit()
    
    mode = input("더하기(+) 혹은 빼기(-)를 선택해주새요: ")
    
    # res = 0
    if mode == '+' or '더하기':
        res = num1 + num2
        print(f"{num1} + {num2} = {res}")
    
    elif mode == '-' or '빼기':
        res = abs(num1 - num2)
        print(f"|{num1} - {num2}| = {res}")
        
    else:
        print("더하기(+) 혹은 빼기(-)만 입력해주세요 !")


# 2일차: 사용자 나이를 입력받아 ‘성인/미성년자’ 출력
def Day_2():
    try:
        age = int(input("나이를 입력해주세요: "))
    except ValueError:
        print("숫자를 입력해주세요 !")
        exit()
        
    if age < 13:
        print("당신은 어린이 입니다 !")
    elif age < 20:
        print("당신은 청소년 입니다 !")
    elif age < 65:
        print("당신은 성인 입니다 !")
    else:
        print("당신은 노년층입니다 !")


# 3일차: 1~100 중 짝수의 합 구하기
def Day_3():
    total = 0
    
    for i in range(2, 101, 2):
        total += i
    
    print(f"1~100 중 짝수의 합: {total}")


# 4일차: 입력받은 5개 점수의 평균 구하기
def Day_4():
    li = []
    
    for i in range(0, 5):
        try:
            score = int(input("점수를 입력해주세요: "))
        except ValueError:
            print("숫자를 입력해주세요 !")
            exit()
        
        li.append(score)
        
    avg = sum(li) / len(li)
    
    print(f"5개 점수의 평균은 {avg:.2f}입니다 !")
    

# 5일차: 문자열 거꾸로 출력, 공백 제거
def Day_5():
    str = input("거꾸로 출력할 문자열을 입력해주세요: ")

    ud = str[::-1].replace(" ", "")

    print(ud)


# 6일차: 섭씨↔화씨 변환 함수 작성
def Day_6():
    def c_to_f(C):
        F = C * 1.8 + 32
        return F
    
    def f_to_c(F):
        C = (F - 32) / 1.8
        
    mode = input("C or F: ").upper()
    
    if mode == 'C':
        try:
            temp = int(input("온도를 입력해주세요: "))
        except ValueError:
            print("숫자를 입력해주세요 !")
            exit()
        print(c_to_f(temp))
        
    if mode == 'F':
        try:
            temp = int(input("온도를 입력해주세요: "))
        except ValueError:
            print("숫자를 입력해주세요 !")
            exit()

        print(f_to_c(temp))


# 메인 실행부
def main(argv: list[str]) -> None:
    args = argv[1:]
    
    if "--day1" in args:
        Day_1()
        return
        
    elif "--day2" in args:
        Day_2()
        return 
       
    elif "--day3" in args:
        Day_3()
        return    
    
    elif "--day4" in args:
        Day_4()
        return   
     
    elif "--day5" in args:
        Day_5()
        return  
      
    elif "--day6" in args:
        Day_6()
        return
    
    else:
        "실행할 수 있는 모듈이 없습니다 !"    

if __name__ == '__main__':
    main(sys.argv)