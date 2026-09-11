"""
a=int(input("введите число: "))
b=str(input("введите операцию: "))
c=int(input("Введите второе число: "))
print("Ответ: ",end="")
if(b not in "+-*/"):
    print("Чо ты ввел")
elif b=="+":
    print(a+c)
elif b=="-":
    print(a-c)
elif b=="*":
    print(a*c)
else:
    print(a/c)
    """
from func import *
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
