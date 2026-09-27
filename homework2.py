"""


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
            text31="1,2,3,4"
            text32=["1","2","3","4"]
            print(f"Тест 1:{text31.split(",")}", end="...\n")
            print(f"Тест 2:{" ".join(text32)}", end="...\n")
        case 4:
            text41="1234*&&Dhs"
            text42="            1234       "
            print(f"Тест 1: {text41.isdigit()}", end="...\n")
            print(f"Тест 2: {text41.isalpha()}", end="...\n")
            print(f"Тест 3: {text42.strip()}", end="...\n")
        case 5:
            text5="          i;lOVE;pYThoN       "
            print(f"Тест 1: {" ".join(text5.strip().capitalize().split(";"))}", end="...\n")

def describe(code):
    print("Вот перечень функций:")
    match code:
        case 1:
            print("1 - Делает все буквы строки большими; \n2 - Делает все буквы строки маленькими; \n3 - Делает первую букву строки большой, а остальные маленькими.")
        case 2:
            print("1 - ищет индекс первого символа строки, которую вам надо найти; \n2 - заменяет выбранную старую строку на новую; \n3 - считает количество символов или сочетаний в данной строке.")
        case 3:
            print("1 - разделяет вашу строку на список элементов, разделенных указанным символом; \n2 - если введена строка, кладет между каждым ее символом указанный,\nесли список - склеивает все элементы указанным символом.")
        case 4:
            print("1 - проверит, состоит ли строка только из цифр;\n2 - проверит, состоит ли строка только из букв;\n3 - удалит пробелы, введеные вами символы по краям строки и вернет ее обработанную.")
        case 5:
            print("Обработает вашу строку, убрав лишние пробелы, разделит слова и исправит регистр букв.")
def work(code,text,number=0,find="",replace1="",replace2="",count="",chto=0,delit="",spisok=[],udalit=0,stroka="",voteto=""):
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
        case 3:
            if number==1:
                print(text.split(delit))
            elif number==2:
                if chto==1:
                    print(text.join(delit))
                elif chto==2:
                    print(delit.join(spisok))
                else:
                    print("Ошибка, чо вы наделали...")
            else:
                print("Ошибка, чо вы наделали...")
        case 4:
            if number==1:
                if text.isdigit():
                    print("Строка состоит только из цифр!")
                else:
                    print("Строка состоит не только из цифр!")
            elif number==2:
                if text.isalpha():
                    print("Строка состоит только из букв!")
                else:
                    print("Строка состоит не только из букв!")
            elif number==3:
                print(text.strip(stroka))
            else:
                print("Ошибка, чо вы наделали...")
        case 5:
            print(" ".join(text.strip().capitalize().split(voteto)))

def unit_tests(code):
    print("Это тут тесты")

def hello(name):
    print(f"Привет, {name}! \n Здесь вы можете выбрать 1 из 5 уровней работы со строками и после ввода необходимых данных получить требуемый результат!\n Пожалуйста, следуйте дальнейшим инструкциям.")

def main():
    text = ""
    find = ""
    replace1 = ""
    replace2 = ""
    count = ""
    chto = 0
    delit=""
    spisok=[]
    udalit=0
    stroka=""
    voteto=""
    number=0
    name=input("Введите ваше имя: ")
    hello(name)
    choose_lvl=int(input("Пожалуйста, введите номер нужного уровня: "))
    unit_tests(choose_lvl)
    tests(choose_lvl)
    describe(choose_lvl)
    if choose_lvl!=5:
        number=int(input("Выберите операцию, только число: "))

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
            else:
                print("Ошибка ввода, попробуйте еще раз!")
        case 3:
            if number==1:
                text = input("Напишите строку: ")
                delit = input("Введите какой символ выступает разделителем: ")
            elif number==2:
                chto = int(input("Что будете вводить? 1 - строка, 2 - список: "))
                if chto==1:
                    text = input("Напишите строку: ")
                    delit = input("Введите какой символ будет между символами: ")
                elif chto==2:
                    kolvo=int(input("Введите количество элементов списка: "))
                    for i in range(1,kolvo+1):
                        spisok.append(input(f"Введите {i} элемент списка: "))
                    delit=input("Введите какой символ будет между всеми элементами списка: ")
                else:
                    print("Ошибка ввода, попробуйте еще раз!")
            else:
                print("Ошибка ввода, попробуйте еще раз!")
        case 4:
            text = input("Напишите строку: ")
            if number==3:
                udalit=int(input("Введите какое количество символов надо учесть для удаления по краям строки: "))
                for i in range(1,udalit+1):
                    stroka+=input(f"Введите {i} элемент, который нужно удалить: ")
        case 5:
            text = input("Напишите строку: ")
            voteto=input("Введите, какой разделитель между вашими словами: ")

    work(choose_lvl,text,number,find,replace1,replace2,count,chto,delit,spisok,udalit,stroka,voteto)

main()
