n = int(input())
wyniki = []

for i in range(n):
    wynik = int(input())
    while wynik < 0 or wynik > 100:
        print('niepoprawny wynik')
        wynik = int(input())
    wyniki.append(wynik)

p = int(input())
wyniki_p = 0
suma = 0
for wynik in wyniki:
    if wynik >= p:
        wyniki_p += 1
        suma += wynik
print('wyniki: ', wyniki)
print('co najmniej prog: ', wyniki_p)
print('suma wynikow: ', suma)
