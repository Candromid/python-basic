import  random

def rock_paper_scissors():
    options = ["камень", "ножницы", "бумага"] # возможные варианты
    player = input("Выберите: камень, ножницы или бумага: ").strip().lower()  #запрос хода игрока
    computer = random.choice(options) #ход компьютера
    print(f"Компьютер выбрал: {computer}")

    # Определение результата
    if player == computer:
        print("Ничья!")
    elif (
            (player == "камень" and computer == "ножницы") or
            (player == "ножницы" and computer == "бумага") or
            (player == "бумага" and computer == "камень")
    ):
        print("Вы победили!")
    elif player in options:
        print("Вы проиграли!")
    else:
        print("Ошибка ввода. Попробуйте ещё раз.")

    main_menu()


def guess_the_number():
    print("Укажи диапозон в котором находится загаданное число! ")
    start = int(input("Начало диапозона: "))
    finish = int(input("Конец диапозона: "))
    count = 0
    while True:
        mid = (start + finish) // 2   # определяем середина диапозона

        # определяем в какую сторону от середины двигаться дальше
        print('Загаданное число равно, меньше или больше', mid)
        answer = int(input('1 - равно, 2 - меньше, 3 - больше '))

        if answer == 1:
            print(f"Я угадал! Вы загадали число {mid}")
            break
        elif answer == 2:
            finish = mid - 1   # ставим концом диапозона середину диапозона и снова находим новую середину
        elif answer == 3:
            start = mid + 1   # cтавим началом диапозона середина диапозона и определяем новую середину отрезка

        count += 1
    print("Количество попыток = ", count)
    main_menu()

def main_menu():
    while True:
        print("Выберите игру, в которую хотите сыграть!")
        print("1 - Камень, ножницы, бумага")
        print("2 - Угадай число! ")
        choice = int(input())

        if choice == 1:
            rock_paper_scissors()
        elif choice == 2:
            guess_the_number()
        else:
            print("Ошибка ввода, введите 1 или 2! ")



main_menu()