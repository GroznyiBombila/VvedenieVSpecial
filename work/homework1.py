def sum(a,c):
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
def cho(a,c):
    """Не надо вводить мусор"""
    return "Чо ты ввел"
def tupoy():
    """Для тяжелых клиентов"""
    return "Вы местом ошиблись"
while True:
    try:
        a=int(input("Введите первое число: "))
        b=str(input("Введите операцию: "))
        c=int(input("Введите второе число: "))
    except ValueError:
        print(tupoy())
        continue

    if b not in "+-/*":
        print(tupoy())
        continue

    else:
        print("Ответ: ",end="")
        try:
            if b=="+":
                print(sum(a,c))
            elif b=="-":
                print(raz(a,c))
            elif b=="*":
                print(proiz(a,c))
            else:
                print(chas(a,c))
        except ZeroDivisionError:
            print(cho(a,c))
        except Exception as e:
            print(f'Ошибка: {e}')
