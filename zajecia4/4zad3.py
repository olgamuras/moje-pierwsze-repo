n = int(input())
liczby = []

for i in range(n):
    liczby.append(int(input()))

suma = 0

for liczba in liczby:
    suma = suma + liczba


srednia = suma / len(liczby)

print('suma:', suma)
print('srednia:', srednia)