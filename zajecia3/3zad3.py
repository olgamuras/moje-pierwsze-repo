n = int(input())
for i in range(1, n):
    liczba = i % 2
    reszta = n % 2
    if liczba == 0:
        print(i)
if reszta == 0:
    print(n)

    
