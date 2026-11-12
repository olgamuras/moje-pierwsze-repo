print('wpisz nieujemna liczbe')
n = int(input())
licznik = 0
while licznik < n:
    p = 2 ** licznik
    licznik = licznik + 1

    if p == 1:
        print('python 0')
    else: print(f'python {p}')