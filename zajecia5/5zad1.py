imie1 = input()
punkty1 = int(input())
if punkty1 < 55:
    ocena1 = 2
else: 
    if punkty1 < 70:
        ocena1 = 3
    else: 
        if punkty1 < 90:
            ocena1 = 4
        else:
            if punkty1 <= 100:
                ocena1 = 5
print( imie1 + ":", ocena1)

imie2 = input()
punkty2 = int(input())
if punkty2 < 55:
    ocena2 = 2
else: 
    if punkty2 < 70:
        ocena2 = 3
    else: 
        if punkty2 < 90:
            ocena2 = 4
        else:
            if punkty2 <= 100:
                ocena2 = 5

print(imie2 + ':', ocena2)

imie3 = input()
punkty3 = int(input())
if punkty3 < 55:
    ocena3 = 2
else: 
    if punkty3 < 70:
        ocena3 = 3
    else: 
        if punkty3 < 90:
            ocena3 = 4
        else:
            if punkty3 <= 100:
                ocena3 = 5
print(imie3 + ':', ocena3)