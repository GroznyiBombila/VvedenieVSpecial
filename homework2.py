"""
Начало программы, ввод приветствия, выбор 1 из 5 уровней
Попадание в уровень и получение его описания, запуск теста и реализация уровня
ВНутри уровня набор методов, которые надо импортировать. Далее реализование ввода строки и дальнейшая ее обработка
Использование функций вместо структур
upper()
lower()
cupitalize()
text1="пРиВет_МИР"
f-строки
name=""
age=""
print(f"Меня зовут {name} мне {age} лет")
"""

def tests(code):
    print(f"Ваш выбранный уровень {code}, давайте проведем тесты...")
    match code:
        case 1:
            text1 = "пРиВет_МИР"
            print(f"Тест 1:{text1.upper()}", end="...\n")
            print(f"Тест 2:{text1.lower()}", end="...\n")
            print(f"Тест 3:{text1.capitalize()}",  end="...\n")
        case 2:
            text2="Ботать_это_круто"
            print(f"Тест 1:{text2.find("круто")}", end="...\n")
            print(f"Тест 2:{text2.replace("круто","не_круто")}", end="...\n")
            print(f"Тест 3:{text2.count("о")}", end="...\n")
        case 3:
            text3="1,2,3,4"
            print(f"Тест 1:{text3.split()}", end="...\n")
            print(f"Тест 2:{" ".join(text3)}", end="...\n")
        case 4:
            print(123)
        case 5:
            print(123)

def describe(code):
    print("Вот перечень функций:")
    match code:
        case 1:
            print("1 - Делает все буквы строки большими; \n 2 - Делает все буквы строки маленькими; \n 3 - Делает первую букву строки большой, а остальные маленькими.")
        case 2:
            print("1 - ищет индекс первого символа строки, которую вам надо найти; \n 2 - заменяет выбранную старую строку на новую; \n 3 - считает количество символов или сочетаний в данной строке.")
        case 3:
            print("1 - разделяет")
def work(code,number,text,find="",replace1="",replace2="",count=""):
    print("Ответ на вашу задачу: ", end=" ")
    match code:
        case 1:
            if number==1:
                print(text.upper())
            elif number==2:
                print(text.lower())
            elif number==3:
                print(text.capitalize())
            else:
                print("Ошибка, чо вы наделали...")
        case 2:
            if number==1:
                print(text.find(find))
            elif number==2:
                print(text.replace(replace1,replace2))
            elif number==3:
                print(text.count(count))
            else:
                print("Ошибка, чо вы наделали...")

def unit_tests(code):
    print("Это тут тесты")

def hello(name):
    print(f"Привет, {name}! \n Здесь вы можете выбрать 1 из 5 уровней работы со строками и после ввода необходимых данных получить требуемый результат!\n Пожалуйста, следуйте дальнейшим инструкциям.")

def main():
    name=input("Введите ваше имя: ")
    hello(name)
    choose_lvl=int(input("Пожалуйста, введите номер нужного уровня: "))
    unit_tests(choose_lvl)
    tests(choose_lvl)
    describe(choose_lvl)
    number=int(input("Выберите операцию, только число: "))

    text = ""
    find = ""
    replace1 = ""
    replace2 = ""
    count = ""

    match choose_lvl:
        case 1:
            text=input("Напишите строку: ")
        case 2:
            text = input("Напишите строку: ")
            if number==1:
                find=input("Введите строку, которую мы ищем: ")
            elif number==2:
                replace1=input("Введите существующую в исходном тексте строку, которую надо заменить: ")
                replace2=input("Введите строку на которую мы заменим найденную: ")
            elif number==3:
                count=input("Введите какие символы или сочетания символов считаем: ")
        case 3:
            print("не доделал")

    work(choose_lvl,number,text,find,replace1,replace2,count)



main()
