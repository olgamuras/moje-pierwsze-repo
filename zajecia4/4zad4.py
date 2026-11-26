n = int(input())
liczby = []

for i in range(n):
    liczby.append(int(input()))

dodatnie = []
for liczba in liczby:
 if liczba > 0:
    dodatnie.append(liczba)

print(f'dodatnie: {dodatnie}')
print(f'liczba dodatnich: {len(dodatnie)}')

