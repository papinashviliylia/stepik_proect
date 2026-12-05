import random
num1 = random.randrange(1, 101)
print('Добро пожаловать в числовую угадайку')

def is_valid(s):
    return s.isdigit() and 1 <= int(s) <= 100

while True:
    s = input('Введите число от 1 до 100: ')
    if not is_valid(s):
        print('Может быть, введем число от 1 до 100?')
        continue

    num2 = int(s)
    if num2 > num1:
        print('Ваше число больше загаданного, попробуйте еще разок')
    elif num2 < num1:
        print('Ваше число меньше заданного, попробуйте ещё разок')
    else:
        print('Вы угадали, поздравляем!')
        break

print('Игра закончена')
