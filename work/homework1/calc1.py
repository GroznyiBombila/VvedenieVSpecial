try:
    a=int(input("Введите первое число: "))
    b=str(input("Введите операцию: "))
    c=int(input("Введите второе число: "))
    print("Ответ: ",end="")
    if b=="+":
        print(a+c)
    elif b=="-":
        print(a-c)
    elif b=="*":
        print(a*c)
    elif b=="/":
        print(a/c)
    else:
        print("Вы местом ошиблись")
except ValueError:
    print("Вы местом ошиблись")
except ZeroDivisionError:
    print("Чо ты ввел")
