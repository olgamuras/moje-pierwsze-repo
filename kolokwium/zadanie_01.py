n = int(input())
if n < 20:
    print('Wystarczy miejsc')
else:
    print('Za mało miejsc')
    brakuje = n - 20
    print('Brakuje miejsc: ', brakuje)