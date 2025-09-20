# Напишите программу, которая возводит в третью степень каждое число от
# 1 до N и выводит результат на экран.
'''
num = int(input("Введите число N: "))
first_num = 1
while first_num != num+1:
    print(first_num, "** 3 = ", first_num ** 3)
    first_num += 1
'''

#Напишите программу, которая считала бы, сколько цифр во вводимом числе.
#Учтите, что программа должна получать только положительные числа и что число 0 имеет одну цифру.
'''
input_num = int(input("Введите число N: "))
digit_count = 0
if input_num == 0:
    digit_count += 1

while input_num != 0:
    if input_num < 0:
        print("Вы ввели отрицательное число, введите заного")
        input_num = int(input("Введите число N: "))
        continue
    last_digit = input_num % 10
    digit_count += 1

    input_num //= 10

print("Кол-во цифр в числе: ", digit_count)
'''

#Напишите программу, в которой считается, сколько задач выполнил Максим за день (восемь часов).
#Если он хотя бы раз взял трубку, то в конце дополнительно выводите сообщение: «Нужно зайти в магазин».
#Дополнительно: сделайте так, чтобы жена не звонила Максиму, если он уже хотя бы раз ответил на звонок в течение рабочего дня.
'''
print("Начался восьмичасовой рабочий день.")
work_hours = 8
first_step = 1
total_of_tasks = 0
flag_about_wife_calls = False
flag_of_calls = True


while first_step != work_hours + 1:
    print(first_step,"- й час")
    task = int(input("Сколько задач решит Максим? "))

    if flag_of_calls:
        wife_calls = int(input("Звонит жена. Взять трубку? (1 — да, 0 — нет): "))
        if wife_calls:
            flag_about_wife_calls = True
            flag_of_calls = False

    total_of_tasks += task

    first_step += 1

print("Рабочий день закончился. Всего выполнено задач: ", total_of_tasks)
if flag_about_wife_calls:
    print("Нужно зайти в магазин")

'''


#Напишите программу, которая по данным числам X, Y, P определяет,
# сколько лет пройдёт, прежде чем сумма достигнет значения Y
'''
vklad_x = int(input("Введите сумму "))
procent_p = int(input("Введите значение ежегодного процента: "))
itog_y = int(input("Введите конечную желаемую сумму: "))
total_year = 0

while vklad_x < itog_y:
    procent_rashet = (vklad_x * procent_p) // 100
    vklad_x += procent_rashet
    total_year += 1

    print(total_year, "год", vklad_x, "+", procent_p, "% =", vklad_x)
print("Кол-во лет для достижения порога: ", total_year)

'''
#Папа-программист любит придумывать для сына небольшие компьютерные игры.
#Что нужно сделать
#Напишите программу-игру, в которой один человек загадывает число от 1 до 10,
#а другой пытается его угадать. Программа должна запрашивать число у пользователя до тех пор,
#пока тот не угадает загаданное. После каждой попытки выводите подсказки,
#больше или меньше загаданного введённое число.
#Также после отгадки выводите количество попыток.
'''

the_hidden_num = 7
try_count = 0
while True:
    try_count += 1
    num = int(input("Введите число: "))
    if num < the_hidden_num:
        print("Число меньше, чем нужно. Попробуйте ещё раз!")
    elif num > the_hidden_num:
        print("Число больше, чем нужно. Попробуйте ещё раз!")
    else:
        break

print("Вы угадали! Количество попыток: ", try_count)

'''
# Алгоритм бинарного поиска числа ! задача про угадддай число от 1 до 100,
# компьютер должен угадать число загаданное пользователем
'''
start = 1
finish = 100
count = 0
while True:
    mid = (start + finish) // 2
    print('Загаданное число равно, меньше или больше', mid)
    answer = int(input('1 - равно, 2 - меньше, 3 - больше '))

    if answer == 1:
        print("Я угадал!")
        break
    elif answer == 2:
        finish = mid - 1
    elif answer == 3:
        start = mid + 1

    count += 1
print("Количество попыток = ", count)
'''

