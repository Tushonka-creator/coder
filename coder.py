from sympy import randprime, primerange
from math import gcd
alphabet = {'а': 1, 'б': 2, 'в': 3,
 'г': 4,
 'д': 5,
 'е': 6,
 'ё': 7,
 'ж': 8,
 'з': 9,
 'и': 10,
 'й': 11,
 'к': 12,
 'л': 13,
 'м': 14,
 'н': 15,
 'о': 16,
 'п': 17,
 'р': 18,
 'с': 19,
 'т': 20,
 'у': 21,
 'ф': 22,
 'х': 23,
 'ц': 24,
 'ч': 25,
 'ш': 26,
 'щ': 27,
 'ъ': 28,
 'ы': 29,
 'ь': 30,
 'э': 31,
 'ю': 32,
 'я': 33}


def find_two_primes():
    p1 = randprime(1, 100)
    p2 = randprime(1, 100)
    while p1 == p2:
        p2 = randprime(1, 100)
    return (p1, p2)


a = find_two_primes()
print(f'(p, q) = {a}')
mod = a[0] * a[1]
print(f'остаток = {mod}')
euler_func = (a[0] - 1) * (a[1] - 1)
print(f'функция эйлера = {euler_func}')
lst = list(primerange(1, euler_func))

for n in lst:
    if gcd(n, euler_func) == 1:
        e = n
        break
values = [x for x in range(1, euler_func + 1)]
d = 0
for elem in values:
    if (int(elem) * e) % euler_func == 1:
        d += int(elem)
        break
print(f'e = {e}')
print(f'd = {d}')
open_key = (e, mod)
private_key = (d, mod)
print(f'открытый ключ = {open_key}')
print(f'закрытый ключ = {private_key}')
b = list(input())
b = [ord(elem) for elem in b]
print(b)
for i in range(len(b)):
    b[i] *= e
    b[i] %= mod

print(b)



