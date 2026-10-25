class Calculator:
    """Калькулятор в виде класса"""
    def __init__(self):
        self.a=0
        self.b=""
        self.c=0

    def summa(self):
        return self.a+self.c

    def raz(self):
        return self.a-self.c

    def proiz(self):
        return self.a*self.c

    def chas(self):
        return self.a/self.c

    def vvod(self):
        self.a=int(input("Введите первое число: "))
        self.b=str(input("Введите операцию: "))
        self.c=int(input("Введите второе число: "))

    def schitat(self):
        if self.b=="+":
            return self.summa()
        elif self.b=="-":
            return self.raz()
        elif self.b=="*":
            return self.proiz()
        else:
            return self.chas()

    def run(self):
        while True:
            try:
                self.vvod()
            except ValueError:
                print("Вы местом ошиблись")
                continue

            if self.b not in ("+","-","*","/"):
                print("Вы местом ошиблись")
                continue

            print("Ответ: ",end="")
            try:
                print(self.schitat())
            except ZeroDivisionError:
                print("Чо ты ввел")
            except Exception as e:
                print(f'Ошибка: {e}')

Calculator().run()
