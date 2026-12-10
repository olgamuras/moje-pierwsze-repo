def dodatnie(liczby):
    wynik = []
    for liczba in liczby:
            if liczba > 0:
                 wynik.append(liczba)
    return wynik
        

n = int(input())
liczby = []

for i in range(n):
    liczby.append(int(input()))

print("oryginalna:", liczby )
print("dodatnie:", dodatnie(liczby))