# -*- coding: utf-8 -*-
"""
Created on Sat Dec 27 15:09:39 2025

@author: kacpe
"""

'''
Korzystając z fragmentów kodu znajdujących się powyżej utwórz własny program minimum o następujących 
cechach: 
● Utwórz macierz NumPy (4 wiersze i 3 kolumny), w której wiersze będą odpowiadać ekspresji 4 różnych 
genów, a kolumny trzem różnym próbom. Wartości ekspresji mogą być dowolnymi liczbami 
zmiennoprzecinkowymi. 
np. 
macierz_ekspresji = np.array([[5.0, 2.5, 7.0], 
                              [3.2, 4.0, 6.0], 
                              [8.1, 9.3, 2.5], 
                              [4.5, 5.7, 6.9]]) 
● Operacje na tablicy: 
○ Zwiększ ekspresję wszystkich genów o 5% i wyświetl wyniki. 
○ Oblicz średnią ekspresję dla każdego genu i wyświetl ją. 
○ Oblicz sumę ekspresji genów dla każdej próby i wyświetl ją. 
● Obsługa brakujących danych (NaN):
○ Zaktualizuj macierz, wprowadzając wartości NaN dla kilku wartości. 
○ Oblicz średnią ekspresję genów, ignorując brakujące dane (NaN). 
● Wyniki: Wyświetl wyniki każdej operacji.
'''
import numpy as np

# Tworzymy macierz: 4 wiersze (geny) x 3 kolumny (próby)
macierz_ekspresji = np.array([
    [5.0, 2.5, 7.0],  # Gen 1
    [3.2, 4.0, 6.0],  # Gen 2
    [8.1, 9.3, 2.5],  # Gen 3
    [4.5, 5.7, 6.9]   # Gen 4
])

print("Macierz ekspresji genów:")
print(macierz_ekspresji)

'''
● Operacje na tablicy: 
○ Zwiększ ekspresję wszystkich genów o 5% i wyświetl wyniki. 
○ Oblicz średnią ekspresję dla każdego genu i wyświetl ją. 
○ Oblicz sumę ekspresji genów dla każdej próby i wyświetl ją. 
'''
macierz_zwiekszona = macierz_ekspresji * 1.05 # Mnożymy macierz przez 1.05 (czyli 100% + 5%)
print("Macierz po zwiększeniu ekspresji o 5%:")
print(np.round(macierz_zwiekszona, 2)) 

srednie_genow = np.mean(macierz_ekspresji, axis=1) # axis=1 oznacza operację wzdłuż rzędów (poziomo)
print("\nŚrednia ekspresja dla każdego genu (Gen 1-4):")
print(np.round(srednie_genow, 2))


sumy_prob = np.sum(macierz_ekspresji, axis=0) # axis=0 oznacza operację wzdłuż kolumn (pionowo)
print("\nSuma ekspresji dla każdej próby (Próba 1-3):")
print(np.round(sumy_prob, 2))


# Wstawiamy NaN w konkretne miejsca (np. Gen 1/Próba 2 oraz Gen 3/Próba 1)
macierz_ekspresji[0, 1] = np.nan
macierz_ekspresji[2, 0] = np.nan

print("\nMacierz z wprowadzonymi brakami danych (NaN):")
print(macierz_ekspresji)

# Funkcja nanmean pomija wartości NaN zamiast psuć wynik
srednie_bez_nan = np.nanmean(macierz_ekspresji, axis=1)

print("\nŚrednia ekspresja genów (ignorując NaN):")
print(np.round(srednie_bez_nan, 2))




