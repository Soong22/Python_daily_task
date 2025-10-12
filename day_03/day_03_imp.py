# sum: 파이썬 내장 함수이므로 쓰지 않는 것이 좋음
# total = 0

# # 합산 중간 과정까지 출력
# for i in range(2, 101, 2):
#     total += i
#     print(f"짝수 {i}까지의 합: {total}")
    
# 최종 합만 출력
total = sum(range(2, 101, 2))
print(f"1부터 100까지 짝수의 합은 {total}입니다!")