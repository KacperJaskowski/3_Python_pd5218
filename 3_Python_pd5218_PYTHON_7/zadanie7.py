# -*- coding: utf-8 -*-
"""
Created on Fri Dec 26 16:11:33 2025

@author: kacpe
"""

'''
Korzystając z fragmentów kodu znajdujących się powyżej utwórz własny program minimum o 
następujących cechach: 
● Zadeklaruj zmienne typu boolean i przypisz im wartości logiczne na podstawie dowolnych 
warunków, np. czy_sekwencja_dna_aktywna = True. 
● Użyj funkcji bool() do sprawdzenia, czy różne zmienne (np. ciąg znaków, lista, liczba) są puste 
lub nie. 
● Przeprowadź kilka operacji arytmetycznych na liczbach, używając operatorów takich jak +, -, *, 
//, %, oraz wypisz wyniki tych operacji. 
● Zastosuj operatory przypisania do zmiany wartości istniejących zmiennych. 
● Użyj operatorów porównania, aby porównać wartości zmiennych. 
'''

'''
Zadeklaruj zmienne typu boolean i przypisz im wartości logiczne na podstawie dowolnych 
warunków, np. czy_sekwencja_dna_aktywna = True.
'''

dlugosc_sekwencji = 1200
czy_sekwencja_dna_aktywna = dlugosc_sekwencji > 0
czy_mutacja_obecna = False

print("Czy sekwencja DNA aktywna:", czy_sekwencja_dna_aktywna)
print("Czy mutacja obecna:", czy_mutacja_obecna)

'''
Użyj funkcji bool() do sprawdzenia, czy różne zmienne (np. ciąg znaków, lista, liczba) są puste 
lub nie.
'''

tekst = "ATGC"
lista_genow = []
liczba = 0

print("Czy tekst jest niepusty:", bool(tekst))
print("Czy lista jest niepusta:", bool(lista_genow))
print("Czy liczba jest niezerowa:", bool(liczba))

'''
Przeprowadź kilka operacji arytmetycznych na liczbach, używając operatorów takich jak +, -, *, 
//, %, oraz wypisz wyniki tych operacji.
'''

a = 15
b = 4

print(f'a = {a}, b = {b}')

print("a + b =", a + b)
print("a - b =", a - b)
print("a * b =", a * b)
print("a // b =", a // b) 

'''
Zastosuj operatory przypisania do zmiany wartości istniejących zmiennych.
'''

liczba_mutacji = 10
liczba_mutacji += 5   # x = x + 5
liczba_mutacji *= 2   # x = x * 2
liczba_mutacji -= 4   # x = x - 4


'''
Użyj operatorów porównania, aby porównać wartości zmiennych.
'''

print("Czy a > b:", a > b)
print("Czy a == b:", a == b)
print("Czy x != a:", liczba_mutacji != a)