def summa(a,c):
    """Выводит сумму а и б"""
    return a+c
def raz(a,c):
    """Выводит разность а и б"""
    return a-c
def proiz(a,c):
    """Выводит произведение а на б"""
    return a*c
def chas(a,c):
    """Выводит частное а на б"""
    return a/c
def cho():
    """Не надо вводить мусор"""
    return "Чо ты ввел"
def tupoy():
    """Для тяжелых клиентов"""
    return "Вы местом ошиблись"
def vvod():
    """Спрашивает числа и операцию"""
    a=int(input("Введите первое число: "))
    b=str(input("Введите операцию: "))
    c=int(input("Введите второе число: "))
    return a,b,c
def schitat(a,b,c):
    """Выбирает нужную операцию"""
    if b=="+":
        return summa(a,c)
    elif b=="-":
        return raz(a,c)
    elif b=="*":
        return proiz(a,c)
    else:
        return chas(a,c)
def main():
    while True:
        try:
            a,b,c=vvod()
        except ValueError:
            print(tupoy())
            continue

        if b not in ("+","-","*","/"):
            print(tupoy())
            continue

        print("Ответ: ",end="")
        try:
            print(schitat(a,b,c))
        except ZeroDivisionError:
            print(cho())
        except Exception as e:
            print(f'Ошибка: {e}')

main()
