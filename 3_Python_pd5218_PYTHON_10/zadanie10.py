# -*- coding: utf-8 -*-
"""
Created on Fri Dec 26 22:16:20 2025

@author: kacpe
"""

'''
Korzystając z fragmentów kodu znajdujących się powyżej utwórz własny program minimum o następujących 
cechach: 
● Zdefiniuj funkcję charakterystyka_białka, która przyjmuje sekwencję białka, masę oraz punkt 
izoelektryczny (pI) jako argumenty nazwane. Zwróć sformatowany tekst, który opisuje białko, 
uwzględniając te trzy wartości. 
● Zaimplementuj w tym samym skrypcie funkcję sumuj_cechy_bialek, która przyjmuje dowolną liczbę 
nazwanych cech białek (masa, pI) za pomocą **kwargs i zwraca sumę mas oraz średnią punktu 
izoelektrycznego. 
'''

def charakterystyka_bialka(*, sekwencja, masa, pI):
    return (f"Białko o sekwencji: {sekwencja}\n"
            f"Masa: {masa} Da\n"
            f"Punkt izoelektryczny (pI): {pI}")

opis = charakterystyka_bialka(
    sekwencja="MKTLLILAVV",
    masa=15000,
    pI=6.8
)

print(opis)


def sumuj_cechy_bialek(**kwargs):
    masy = []
    pI_wartosci = []

    for klucz, wartosc in kwargs.items():
        if "masa" in klucz:
            masy.append(wartosc)
        elif "pI" in klucz:
            pI_wartosci.append(wartosc)

    suma_mas = sum(masy) if masy else 0
    srednie_pI = sum(pI_wartosci) / len(pI_wartosci) if pI_wartosci else 0

    return suma_mas, srednie_pI

suma_mas, srednie_pI = sumuj_cechy_bialek(
    masa1=15000, pI1=6.8,
    masa2=22000, pI2=7.2,
    masa3=18000, pI3=5.9
) #Tutaj kolejnosc nie ma znaczenia funkcja zaglada do sumuj_cechy_białek i po kluczach segreguje je, a potem wykonuje obliczenia
#Ta linijka jest "workiem" z którego czerpie funkcja zdefiniowana wyżej

print("Suma mas:", suma_mas)
print("Średnie pI:", srednie_pI)
