print('wpisz dodatnia liczbe n')
n = int(input())
poprawne = 0

for liczba in range(1, n+1):
    print(f'podaj kwadrat liczby {liczba}')
    proby = 0 
    zaliczone = False

    while proby < 3 and not zaliczone:
        odpowiedz = int(input())
        proby = proby + 1

        if odpowiedz == liczba * liczba:
            print('poprawna odpowiedz')
            zaliczone = True
            poprawne = zaliczone + 1
        else:
            print('bledna odpowiedz')

print(f'poprawnie rozwiązane: {poprawne}')