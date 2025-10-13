# for문
total = 0
for i in range(2, 101, 2):
    total += i
    
print(f"1~100 중 짝수의 합: {total}")

# sum() 함수

total = sum(range(2, 101, 2))
print(f"1~100 중 짝수의 합: {total}")