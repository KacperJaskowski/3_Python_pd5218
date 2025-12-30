# -*- coding: utf-8 -*-
"""
Created on Thu Dec 18 21:52:18 2025

@author: kacpe
"""

'''
Korzystając z fragmentów kodu znajdujących się w tym podrozdziale utwórz własny program minimum o 
następujących cechach: 
● Zdefiniowanie zmiennej przechowującej sekwencję DNA jako ciąg znaków (str) 
● Wyświetlenie wartości zmiennej i jej typu w jednej linijce 
● Konwersja typu tej zmiennej na listę (list) 
● Ponowne wyświetlenie wartości zmiennej i jej typu 
Dodatkowo przemyśl czy możesz użyć w jakimś kontekście w tym programie funkcji range(). 
'''
sekwencja = str("AACTCGGGCAAT")
print (sekwencja, type(sekwencja))

sekwencja_lista = list(sekwencja)
print (sekwencja_lista, type(sekwencja_lista))


pierwszy_kodon = ''.join(sekwencja_lista[i] for i in range(0, 3))
print(pierwszy_kodon)
