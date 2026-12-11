import math

unit = "m"

delka = float(input("Zadej délku kvádru v metrech: "))
sirka = float(input("Zadej šířku kvádru v metrech: "))
vyska = float(input("Zadej výšku kvádru v metrech: "))
cara = "=" * 40


print(cara)

print('MATEMATICKE VYPOCTY KVADRU' .center(40))

print(cara)

print(f"Objem kvádru je: {delka * sirka * vyska} {unit}")
print(f"Obsah podstavy kvádru je: {delka * sirka} {unit}")
print(f"Obsah 1. a 3. boční stěny kvádru je: {vyska * sirka} {unit}")
print(f"Obsah 2. a 4. boční stěny kvádru je: {vyska * delka} {unit}")

print(cara)
