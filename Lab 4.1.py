import math
# zad 1
def kwadrat(a):
        return a*a
liczba = float(input("podaj liczbę:"))
print("Kwadrat podanej liczby to: ", kwadrat(liczba))

#zad 2
def odwrotnie(slowo):
    return slowo[::-1]
podaj = input("Podaj string: ")
print("Odwrócony string to: " , odwrotnie(podaj))
# zad3
def powitanie(imie="Użytkowniku",jezyk="polski"):
    if jezyk == "polski":
        return (f"Witaj,{imie}")
    elif jezyk == "angielski":
        return (f"Hello,{imie}")
    elif jezyk == "niemiecki":
        return (f"Guten Morgen,{imie}")
    else:
        return (f"Witaj,{imie}")
# podaj2 = input("Jakie jest twoje imie: ")
# podaj3 = input("Podaj swój ojczysty język: ").lower()
# print(powitanie(podaj2, podaj3))

print(powitanie())
print(powitanie("Anna"))
print(powitanie("John", "angielski"))
print(powitanie("Hans", "niemiecki"))
print(powitanie("Maria", "hiszpański"))
print(powitanie(jezyk="angielski"))
# zad4
def srednia(lista):
    return sum(lista)/len(lista)
liczby = [4,5,88,125,100,200,78,66,23421,899,287]
print(srednia(liczby))
# zad5
def BMI(wzrost, waga):
    wskaznik = waga / (wzrost / 100) ** 2
    if wskaznik < 18.5:
        zakres = "niedowaga"
    elif wskaznik < 25:
        zakres = "pożądana masa ciała"
    elif wskaznik < 30:
        zakres = "nadwaga"
    elif wskaznik < 35:
        zakres = "otyłość I stopnia"
    elif wskaznik < 40:
        zakres = "otyłość II stopnia"
    else:
        zakres = "otyłość III stopnia"
    return wskaznik, zakres

wart1 = float(input("Podaj swój wzrost w cm: "))
wart2 = float(input("Podaj swoją wagę w kg: "))
wynik, opis = BMI(wart1, wart2)
print(f"Twoje BMI to {wynik:.2f} - {opis}")
# zad 6
def pole(a,b,c):
    if a<=0 or b<=0 or c<=0:
        raise ValueError("Boki muszą być większe od zera")
    if a+b<=c or a+c<=b or b+c<=a:
        raise ValueError("Z takich boków nie da sie zbudowac trójkąta")
    s = (a + b + c) / 2
    P = math.sqrt(s * (s - a) * (s - b) * (s - c))
    return P
try:
    a = float(input("Podaj bok a: "))
    b = float(input("Podaj bok b: "))
    c = float(input("Podaj bok c: "))
    print(f"Pole trójkąta: {pole(a,b,c)}")
except ValueError as blad:
    print("Błędne dane", blad)
# zad7
def potega(a,n):
    if n == 0:
        return 1
    elif n<0:
        raise ValueError("Potęga nie moze byc ujemna")
    else:
        return a * potega(a,n-1)
a = int(input("Podaj liczbę"))
n = int(input("do jakiej potęgi  ją podniesc ?"))
print(potega(a,n))

# zad8
def funkcja(*liczby):
    for element in liczby:
        print(element)
    return max(liczby)
argumenty = funkcja(1,2,3,4,5,6,7,8,9,10)
print("Najwieksza wartosc", argumenty)
# zad9
def ciagF(n):
    if n == 0:
        return 0
    elif n == 1:
        return 1
    elif n<0:
        raise ValueError("n nie moze byc ujemne")
    else:
        wynik= ciagF(n-1) + ciagF(n-2)
        return wynik
n =  int(input("podaj liczbę: "))
print(ciagF(n))
# zad10
def zbiory(a,b):
     set1= set(a)
     set2= set(b)
     wynik = set1 & set2
     return list(wynik)
print("Część wspolna to : " ,zbiory([1,2,3,4,5,6,7,8,9,10],[5,6,7,8]))




