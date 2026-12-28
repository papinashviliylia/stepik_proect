text = input()
t = text.split()
en = 'abcdefghijklmnopqrstuvwxyz'
En = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'

result = []
for char in t:
    step = len([i for i in char if i.isalpha()])
    word = '' 
    for k in char:
        if k in En:
            current_ind = En.index(k)
            ind_shift = (current_ind + step) % 26
            word += En[ind_shift]
        elif k in en:
            current_ind = en.index(k)
            ind_shift = (current_ind + step) % 26
            word += en[ind_shift]
        else:
            word += k
    result.append(word)
    
print(' '.join(result))
