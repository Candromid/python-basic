def calculate_summ_of_digit(number):
    summ = 0
    while number != 0:
        last_dig = number % 10
        summ += last_dig
        number //= 10
    print("Сумма цифр: ", summ)
    mainMenu()


def max_digit(number):
    max_dig = 0
    while number != 0:
        last_dig = number % 10
        if max_dig < last_dig:
            max_dig = last_dig
        number //= 10
    print("Максимальная цифра: ", max_dig)
    mainMenu()


def min_digit(number):
    min_dig = number % 10
    while number != 0:
        last_dig = number % 10
        if min_dig > last_dig:
            min_dig = last_dig
        number //= 10
    print("Минимальная цифра: ", min_dig)
    mainMenu()





def mainMenu():

    number = int(input("Введите число: "))


    print("Введите номер действия: ")
    print("1 - сумма цифр")
    print("2 - максимальная цифра")
    print("3 - минимальная цифра")
    choice = int(input())

    if choice == 1:
        calculate_summ_of_digit(number)
    elif choice == 2:
        max_digit(number)
    elif choice == 3:
        min_digit(number)
    else:
        print("Ошибка ввода, необходимо ввести только 1 или 2 или 3!")
        mainMenu()





mainMenu()


