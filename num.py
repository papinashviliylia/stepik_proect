def binary(n, numer_2):
    if n == 0:
        return '0'
    num = ''
    while n > 0:
        n1 = n % numer_2
        num += str(n1)
        n = n // numer_2
    num = num[::-1]
    return num

def octal(n, numer_8):
    if n == 0:
        return '0'
    num = ''
    while n > 0:
        n1 = n % numer_8
        num += str(n1)
        n = n // numer_8
    num = num[::-1]
    return num
    
def hex(n, numer_16):
    if n == 0:
        return '0'
    alph = {10: 'A', 11: 'B', 12: 'C', 13: 'D', 14: 'E', 15: 'F'}
    num = ''
    while n > 0:
        n1 = n % numer_16
        if n1 in alph:
            num += alph[n1]
        else:
            num += str(n1)
        n = n // numer_16
    num = num[::-1]
    return num

n = int(input())
numer_2 = 2
numer_8 = 8
numer_16 = 16

print(binary(n, numer_2))
print(octal(n, numer_8))
print(hex(n, numer_16))
    
