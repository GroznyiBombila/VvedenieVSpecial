OPERATIONS={
    "+": lambda a,c: a+c,
    "-": lambda a,c: a-c,
    "*": lambda a,c: a*c,
    "/": lambda a,c: a/c
}

MESSAGES={
    "value": "Вы местом ошиблись",
    "zero": "Чо ты ввел"
}

while True:
    try:
        a=int(input("Введите первое число: "))
        b=str(input("Введите операцию: "))
        c=int(input("Введите второе число: "))
    except ValueError:
        print(MESSAGES["value"])
        continue

    if b not in OPERATIONS:
        print(MESSAGES["value"])
        continue

    print("Ответ: ",end="")
    try:
        print(OPERATIONS[b](a,c))
    except ZeroDivisionError:
        print(MESSAGES["zero"])
    except Exception as e:
        print(f'Ошибка: {e}')
