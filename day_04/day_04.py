import numpy as np

li = []

for i in range(0, 5):
    score = int(input("점수를 입력해주세요: "))
    li.append(score)
    
avg = np.mean(li)
print(f"위 점수의 평균은 {avg}입니다 !")