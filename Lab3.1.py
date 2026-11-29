#zad 1
paliwo = 100
paliwo_zuzyte_na_s = 10
czas = 0

while paliwo > 0:
    print("Pozostałe paliwo:", paliwo)
    paliwo = paliwo - paliwo_zuzyte_na_s
    czas += 1

print("Koniec lotu.")

#zad 2
x = 2
ile = 0

while ile < 10:
    i = 2

    while i < x:
        if x % i == 0:
            break
        i += 1

    else:
        if ile > 0:
            print(",", end="")

        print(x, end="")
        ile += 1

    x += 1
#zad 3
Ulice = ["Jagodowa",
"Lipowa",
"Kwiatowa",
"Kasztanowa",
"Polna"]

for ulica  in Ulice:
    for blok in range(1,6):
        for mieszkanie in range(1,11):
            print(ulica,blok,mieszkanie)
#zad 5
for i in range(80, -1, -4):
    print(i)
zad 6
while True:
    liczba = int(input("Podaj liczbę: "))

    if liczba < 0:
        break

    print(liczba)
#zad 8
tekst = "Python jest super"
print(tekst[0])
print(tekst[-1])
print(tekst[0::2])
print(tekst[1::3])
print(tekst[10::])
print(tekst[::-1])
Zad 9
imie = input("podaj imie ")

wiek = int(input(" podaj wiek "))

nazwisko = input(" podaj nazwisko ")

print(f"Witaj {imie}")

print(f"Twoj wiek to {wiek}")

print(f"Twoje inicjały to {imie[0]} {nazwisko[0]}")

tekst = input(" podaj tekst")

print(tekst*5)


tekst2 =input(" podaj tekst2 ")

tekst3 =input("podaj tekst3")

tekst4 = tekst2+tekst3

print(tekst4)

tekst5 = input(" podaj tekst5")

tekst6 = input(" podaj tekst6")

tekst7 = tekst5+tekst6
tekst7 = tekst7[:len(tekst7)//2]

print(tekst7)