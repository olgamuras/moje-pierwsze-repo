n = int(input())
lista =  []
for i in range(n):
    lista.append(int(input()))

najwieksza = lista[0]
indeks = 0

for i in range(n):
    if lista[i] > najwieksza:
        najwieksza = lista[i]
        indeks = i

print('najwieksza: ', najwieksza)
print('indeks: ', indeks)