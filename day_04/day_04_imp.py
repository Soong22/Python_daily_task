# 파이썬 기본 문법으로..
li = []

for i in range(0, 5):
    # 예외 처리 !!
    try:
        s = int(input("점수를 입력해주세요: "))
    except ValueError:
        print("숫자만 입력해주세요!")
        exit()
    li.append(s)
    
avg = sum(li) / len(li)

# 소수점 2자리 까지
print(f"위 점수의 평균은 {avg:.2f}점 입니다 !")