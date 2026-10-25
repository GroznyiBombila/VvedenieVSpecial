def calc():
    """Калькулятор целиком в одной функции"""
    while True:
        try:
            a=int(input("Введите первое число: "))
            b=str(input("Введите операцию: "))
            c=int(input("Введите второе число: "))
        except ValueError:
            print("Вы местом ошиблись")
            continue

        if b not in ("+","-","*","/"):
            print("Вы местом ошиблись")
            continue

        print("Ответ: ",end="")
        try:
            if b=="+":
                print(a+c)
            elif b=="-":
                print(a-c)
            elif b=="*":
                print(a*c)
            else:
                print(a/c)
        except ZeroDivisionError:
            print("Чо ты ввел")
        except Exception as e:
            print(f'Ошибка: {e}')

calc()
