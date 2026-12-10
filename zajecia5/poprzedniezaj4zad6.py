n = int(input())
wyniki = []

for i in range(n):
    wynik = int(input())
    while wynik < 0 or wynik > 100:
        print("niepoprawny wynik")
        wynik = int(input())
    wyniki.append(wynik)
    


srednia = sum(wyniki) / len(wyniki)
zaliczenia = 0
for w in wyniki:
    if w >= 50:
        zaliczenia = zaliczenia +1

    print(f'wyniki: {wyniki}')
    print(f'srednia: {srednia}')
    print(f'liczba zaliczen: {zaliczenia}')