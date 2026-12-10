n = int(input())
liczby = []
for i in range(n):
    liczba = int(input())
    liczby.append(liczba)
    szukana = int(input())
    znaleziono = False 
    for indeks in range(len(liczby)):
        if liczby[indeks] == szukana:
            print('indeks:', indeks)
            znaleziono = True
    if znaleziono == False:
        print('nie znaleziono')