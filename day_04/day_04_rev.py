# 점수를 넣을 리스트 초기화
li = []

for i in range(0, 5):
    # 점수 5개 입력받기
    try:
        score = int(input("점수를 입력해주세요: "))
    except ValueError:
        print("숫자를 입력해주세요 !")
        exit()
        
    # 입력받은 점수 리스트에 넣기
    li.append(score)
    
# 파이썬 내장 함수로 점수의 평균 구하기
avg = sum(li) / len(li)

# numpy로 점수의 평균 구하기
import numpy as np
avg = np.mean(li)

print(f"5개 점수의 평균은 {avg:.2f}점 입니다 !")