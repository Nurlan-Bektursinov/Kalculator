while True:
    a=int(input("1-san: "))
    b=input("Amel: +, -, *, /.")
    c=int(input("2-san"))
    if b=='+':
        print(a+c)
    elif b=='-':
        print(a-c)
    elif b=='*':
        print(a*c)
    elif b=='/':
        print(a/c)
    else:
        print("Zatlardi duris kiritkeninizge itibar berin!!!")