try:
    s = str(input("거꾸로 출력을 원하는 문자열을 입력하세요: "))
except ValueError:
    print("문자열을 입력해주세요 !")
    exit()
    
ud = s[::-1].replace(" ", "")
print(ud)