# zad 1
Moja_lista = [1,17,3,5,3,4,86,90,2,21]
print(Moja_lista)
ext=[22222]
Moja_lista.append(100)
print(Moja_lista)
Moja_lista.insert(1,100)
print(Moja_lista)
Moja_lista.extend(ext)
print(Moja_lista)
Moja_lista.remove(1)
print(Moja_lista)
Moja_lista.pop()
print(Moja_lista)
print(Moja_lista[7])
print(Moja_lista.pop())
Moja_lista.sort()
print(Moja_lista)
Moja_lista.reverse()
print(Moja_lista)
Moja_lista.clear()
print(Moja_lista)

zad 2
Imiona = ["Jan","Andrzej","Katarzyna","Rozalia"]
Imiona.sort()
print(Imiona)
kolejne= ["Stanisław","Zenobia"]
Imiona.extend(kolejne)
print(Imiona.pop())

Imiona.reverse()
Imiona.extend(Imiona.copy())
print(Imiona)
zad 3 pojawia sie w lab 3.1
zad 5
dni_tygodnia = ("Poniedziałek","Wtorek","Środa","Czwartek","Piątek","Sobota","Niedziela")
print(dni_tygodnia)

zad 6
owoce = ('jabłko', 'banan', 'gruszka', 'banan', 'banan', 'malina')
print(owoce.count('banan'))

zad7
moja_krotka= (10, 2, 6, 6, 9, 13, 0,1)
help_lista = list(moja_krotka)
help_lista.sort()
moja_krotka = tuple(help_lista)
print(moja_krotka)

zad 8
stopnie = (
"Szeregowy",
"Kapral",
"Sierżancie",
"Porucznik",
"Kapitan",
"Major",
"Pułkownik",
)

ilosc_stopni= len(stopnie)
print(ilosc_stopni)

Major_index = stopnie.index("Major")
print(Major_index)

Pułkownik_występowanie = "Pułkownik" in stopnie
print(Pułkownik_występowanie)

zad 9

zakupy = {'mleko':5,'chleb':3,'masło':8,'banany':12,'nutella':15,'ser_zolty':17,'oreo_bo_przeciez_dziecko_chce_i_sie_drze_na_cala_biedronke':10}

suma = sum(zakupy.values())

print(zakupy)
print(f'łączna suma zakupów to {suma} pln')