print('wpisz nieujemna liczbe')
n = int(input())
for i in range(n):
    p = 2 ** i 
    if p == 1:
        print('python 0')
    else: print(f'python {p}')