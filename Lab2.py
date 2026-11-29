#zad 1
punkty = int(input("Podaj ilość zdobytych punktów: "))

if punkty > 80:
    print("Egzamin zaliczony w terminie zerowym")
elif 50<=punkty<=80:
    print("Możesz poprawic wynik")
else:
    print("Musisz poprawic egzamin")
#zad 2
x = int(input("Podaj pierwsza liczbe"))
y = int(input("Podaj drugą liczbe"))
z = int(input("Podaj trzecią liczbe"))

if x > y:
    temp = x
    x = y
    y = temp

if x > z:
    temp = x
    x = z
    z = temp

if y > z:
    temp = y
    y = z
    z = temp

print("Liczby od najmniejszej do największej:", x, y, z)

#zad 3
Nazwa_Pliku ='Raport.xlsx'
if Nazwa_Pliku.endswith("xlsx"):
    print("Tak")
else:
    print("Nie")

#zad 5
a
plik = open("notowania_gieldowe.txt","r")
print(plik.read())
plik.close()
b
plik = open("notowania_gieldowe.txt","a")
plik.write("Alr, 113\n")
plik.close()
plik = open("notowania_gieldowe.txt","r")
print(plik.read())
plik.close()

#zad 6

if litera.islower():
   print(f"podana została mała litera  {litera}")
else:
   print(f"podana zostana duża litera  {litera}")

#zad 7
Hasło = 'pk47!jy0893'

if len(Hasło)==11 and "!" in Hasło:
    print("Hasło jest poprawne")
else:
    print("Hasło jest nie poprawne")

#zad 8
text = "Studiuję-informatykę"
print(text[0:3])
print(text[-2:])
#zad 9
tekst = input("Podaj tekst ")
x = tekst.swapcase()
print(x)
