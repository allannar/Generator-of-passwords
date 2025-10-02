import random
import time
print('Это генератор рандомных надёжных паролей!')
time.sleep(2)
chards = '+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890'
len_password = int(input('Какова длинна пароля:'))
time.sleep(2)
new_password = ''
for i in range(len_password):
    symbal = random.choice(chards)
    new_password = new_password + symbal
print('Вот ваш пароль:' + new_password)

