# -*- coding: utf-8 -*-
"""
Created on Thu Dec 18 21:32:19 2025

@author: kacpe
"""

'''
Korzystając z fragmentów kodu znajdujących się w podrozdziale “Zmienne” utwórz własny program składający 
się minimum z 6 linijek kodu, w którym wykorzystasz minimum 2 zmienne, funkcję type() oraz print(), wyświetlisz 
wiele zmiennych o różnych typach za pomocą funkcji print() oraz umieścisz minimum 2 komentarze. 
'''

'''
Definiowanie zmiennych
'''

alfabet = "ABCDEF"
liczby = (1, 2, 3, 4) 
pi = 3.14

'''
Identyfikacja typu zmiennych
'''

print("typ zmiennej alfabet", type(alfabet))
print("typ zmiennej liczby", type(liczby)) #wyjdzie klasa tuple która oznacza listę
print("typ zmiennej pi", type(pi))

print("typ pierwszego elementu zmiennej liczby", type(liczby[0]))