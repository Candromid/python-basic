timer = int(input("Введите время для обратного отсчёта (в секундах): "))
print(f"Таймер установлен на {timer} секунд")

break_time = 0

for time in range(timer, 0, -1):
    print(f"Осталось: {time} секунд")
    answer = int(input("Введите 1, если еда готова, или 0, чтобы продолжить: "))
    if answer == 1:
        break_time += time
        print(f"Ваша еда готова, можете забрать! Таймер был прерван на {break_time} секундах.")
        break
    elif answer == 0:
        continue
print('Ваша еда готова. Осторожно, горячo!')

