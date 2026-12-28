import math
import random
import time
import datetime
import keyword
from keyword import iskeyword


#zad4
Sz_liczba = random.randint(0,99999999999)
print(f"Twoja sczęśliwa liczba to: {Sz_liczba}")

roczniki = [1989, 1994, 1998, 2000, 2001, 2002, 2002, 2003, 2003, 2004, 2004, 2005]
print("Szczęśliwy rocznik to:", random.choice(roczniki))

#zad5
lista = list(range(1,50))
print(f"Wylosowane liczby to: {random.sample(lista,6)}")

#zad6
# sekundy = int(input("podaj liczbę sekund: "))
#
# while sekundy > 0 :
#     print(f"Pozostalo: {sekundy}")
#     time.sleep(1)
#     sekundy -= 1
# print("Koniec czasu")

#zad 7



miesiace = ["stycznia","lutego","marca","kwietnia","maja","czerwca","lipca","sierpnia","września","października","listopada","grudnia"
]
def data(data):
    return f"{data.day} {miesiace[data.month-1]} {data.year}"
dzisiaj = datetime.date.today()
ostatni_lab = datetime.date(2026,12,19)
kolokwium = datetime.date(2027,2,13)

ile =(dzisiaj - ostatni_lab).days
zostalo = (kolokwium - dzisiaj).days

print(f"dziisaj jest {data(dzisiaj)}")
print(f"Ostatnie laboratoria odbyły sie: {data(ostatni_lab)},mineło od nich {ile} dni")
print(f"Kolowium odbędzie się: {kolokwium},pozostało {zostalo} dni ")

#zad 8
slowa = ("for","print","break","done","bad")

for slowo in slowa:
    print(slowo,iskeyword(slowo))
#zad9
print("math",dir(math))
print("tuple",dir(tuple))
print("keyword",dir(keyword))
#zad10
a=int(input("Podaj poczatek przedziału"))
b=int(input("Podaj koniec przedziału"))
lista = []
for i in range(10):
    lista.append(random.randint(a,b))
krot = tuple(lista)

iloczyn = 1
for liczba  in krot:
    iloczyn *= liczba
n = len(krot)
srednia = iloczyn **(1/n)
print("Krotka",krot)
print(f"srednia geometryczna:{srednia:.2f}")