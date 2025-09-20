# Простой несложный путь для определения простое число или составное.
def isPrime(num):
    isPrime = True
    for divider in range(2, num):
        if num % divider == 0:
            isPrime = False
            break

    if isPrime:
        print("Число простое")
    else:
        print("Число составное")





for nums in range(5):
    number = int(input())
    isPrime(number)
