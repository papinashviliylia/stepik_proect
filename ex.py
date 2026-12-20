import random

digits = '0123456789'
lowercase_letters = 'abcdefghijklmnopqrstuvwxyz'
uppercase_letters = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
punctuation = '!#$%&*+-=?@^_'


dig_on = input('Включать ли цифры 0123456789? (y/n): ')
upper_on = input('Включать ли прописные буквы ABCDEFGHIJKLMNOPQRSTUVWXYZ? (y/n): ')
lower_on = input('Включать ли строчные буквы abcdefghijklmnopqrstuvwxyz? (y/n): ')
symbol_on = input('Включать ли символы !#$%&*+-=?@^_? (y/n): ')
similar_off = input('Исключать ли неоднозначные символы il1Lo0O? (y/n): ')

def form_chars():
    chars = ''
    if dig_on.lower() == 'y':
        chars += digits
    if upper_on.lower() == 'y':
        chars += uppercase_letters
    if lower_on.lower() == 'y':
        chars += lowercase_letters
    if symbol_on.lower() == 'y':
        chars += punctuation
    if similar_off.lower() == 'y':
        for el in 'il1Lo0O':
            chars.replace(el,'')
    return chars

def lenght_password():
    len_pass = int(input('Введите длину пароля'))
    return len_pass

def generate_password(lenght, chars):
    password = ''
    p = random.sample(chars, lenght)
    password += ''.join(p)
    return password

def create_password_list():
    n = int(input('Введите количество паролей:'))
    len_pass = lenght_password()
    chars = form_chars()
    for i in range(n):
        print(generate_password(len_pass, chars))


create_password_list()
