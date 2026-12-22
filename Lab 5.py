from time import struct_time

import pandas as pd


#print (pd.__version__)

# zadanie 1

df = pd.read_csv('demografia.csv',
decimal = '.',
na_values=['NaN','NA','n/a','.'])

print(df)

# zadanie 2

najwiekszy = df['2022'].idxmax()
print(najwiekszy)

# zadanie 3

liczby = df.drop(columns='KRAJE')
maks_w_latach = liczby.max()
najwiekszy2 = maks_w_latach.max()
rok = maks_w_latach.idxmax()
wiersz = df[rok].idxmax()
print("Największy przyrost:", najwiekszy2)
print("Rok:", rok)
print("Kraj:", df.loc[wiersz,'KRAJE'])

# zadanie 4

pracownicy = pd.DataFrame({
    'ID': [1,2,3,4,5],
    'Imię': ['Anna','Jan','Katarzyna','Tomasz','Michał'],
    'Nazwisko': ['Kowalska', 'Nowak', 'Wiśniewska', 'Kaczmarek', 'Zieliński'],
    'Stanowisko': ['Manager', 'Programista', 'Konsultant', 'Programista', 'Manager'],
    'Wiek': [35, 28, 40, 30, 45],
    'Pensja': [8000, 4500, 6000, 5000, 7000]
}
)
print(pracownicy)

#a)

print("\na) Pensja >5000:")
print(pracownicy[pracownicy['Pensja']>5000])
#b)
print("\nb) Posortowaniu wg wieku:")
print(pracownicy.sort_values(by='Wiek'))
#c)
print("\nc) Średnia zarobków wg stanowiska:")
print(pracownicy.groupby('Stanowisko')['Pensja'].mean())
#d)
zmiany = pd.DataFrame({'ID': [2, 4],
                       'Nowe_Stanowisko': ['Senior_Programista', 'Manager']})
polaczone = pd.merge(pracownicy, zmiany, on = 'ID')
print("\nd) Pracownicy po zmianie stanowiska:")
print(polaczone)
#e)
pracownicy.to_csv('pracownicy.csv', index=False, encoding='utf-8-sig')
print("\ne) Zapisano plik pracownicy.csv")
#f)
df2 = pd.read_csv('pracownicy.csv')
print(df2)

#zadanie 5

studenci = pd.DataFrame({'Nr_Albumu': [1, 2, 3, 4, 5],
                         'Imię': ['Anna', 'Jan', 'Katarzyna', 'Tomasz', 'Michał'],
                         'Nazwisko': ['Kowalska', 'Nowak', 'Wiśniewska', 'Kaczmarek', 'Zieliński'],
                         'Ocena': [4.5, 3.0, 5.0, 4.0, 2.5],
                         'WiekS': [22, 21, 24, 23, 25]
                         })
#a
pow4= studenci[studenci['Ocena']>4.0]
print("\na) Studenci z oceną powyżej 4.0")
print(pow4)
#b
sortwiek=studenci.sort_values(by='WiekS')
print("\nb) Studenci posortowani wg wieku")
print(sortwiek)
#c
sredocen=studenci.groupby('Ocena')['WiekS'].mean()
print("\nc) Średnia wieku w grupie wg oceny ")
print(sredocen)
#d
poprawka = pd.DataFrame({'Nr_Albumu': [2, 5],
                         'Ocena_poprawka': [4.0, 3.5]})
polaczone2 = pd.merge(studenci, poprawka, on='Nr_Albumu', how ='left')
print("\nd) Oceny z pierwszego terminu i poprawki (wg klucza: Nr_Albumu)")
print(polaczone2)
#e
studenci.to_csv('studenci.csv', index=False, encoding='utf-8-sig')
print("\ne) Zapisano do pliku studenci.csv")
#g
nowy_stud = studenci.loc[len(studenci)]=[6, 'Marian', 'Rutkowski', 5.0, 70]
print(studenci)
#h
unikalne = studenci['Ocena'].unique()
print("\nh) Unikalne Oceny:")
print(unikalne)
#i
piatki = (studenci['Ocena']==5.0).sum()
print("\ni) Liczba studentów z ocena 5.0")
print(piatki)