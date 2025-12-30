# -*- coding: utf-8 -*-
"""
Created on Sat Dec 27 15:12:09 2025

@author: kacpe
"""

'''
Korzystając z fragmentów kodu znajdujących się powyżej utwórz własny program minimum o następujących 
cechach: 
● Przygotowanie danych: 
● Utwórz dane dotyczące ekspresji trzech genów (GenA, GenB, GenC) w trzech próbkach 
(Proba1, Proba2, Proba3), jak w przykładzie: 
proby = ['Proba1', 'Proba2', 'Proba3'] 
ekspresja = np.array([ 
    [5.1, 2.3, 7.8],  # Ekspresja GenA 
    [3.2, 4.5, 6.1],  # Ekspresja GenB 
    [4.8, 5.5, 3.9]   # Ekspresja GenC 
]) 
● Tworzenie wykresów w Matplotlib: 
○ Wykres liniowy: Utwórz wykres liniowy pokazujący zmiany ekspresji każdego genu w trzech 
próbkach. Użyj różnych kolorów dla każdego genu oraz dodaj tytuł i etykiety osi. 
○ Wykres słupkowy: Stwórz wykres słupkowy porównujący ekspresję genów w każdej próbce. 
Upewnij się, że każda grupa genów jest oznaczona różnym kolorem. 
○ Wykres rozrzutu: Porównaj ekspresję dwóch wybranych genów (GenA i GenB) przy pomocy 
wykresu rozrzutu. 
● Eksport wykresu: 
○ Zapisz przynajmniej jeden z utworzonych wykresów do pliku PNG o nazwie 
ekspresja_genow.png.
'''

import numpy as np
import matplotlib.pyplot as plt

'''
Utwórz dane dotyczące ekspresji trzech genów (GenA, GenB, GenC) w trzech próbkach 
(Proba1, Proba2, Proba3)
'''
proby = ['Proba1', 'Proba2', 'Proba3']
geny = ['GenA', 'GenB', 'GenC']

ekspresja = np.array([
    [5.1, 2.3, 7.8],  # Ekspresja GenA w 3 próbkach
    [3.2, 4.5, 6.1],  # Ekspresja GenB
    [4.8, 5.5, 3.9]   # Ekspresja GenC
])

# Wykres liniowy
plt.figure(figsize=(6, 4)) 
for i, gen in enumerate(geny): 
    plt.plot(proby, ekspresja[i], marker='o', label=gen) 
plt.title('Wykres liniowy ekspresji genów w próbkach') 
plt.xlabel('Próbki') 
plt.ylabel('Ekspresja') 
plt.legend(title="Geny") 
plt.grid(True) 
plt.savefig('ekspresja_genow_wykres_liniowy.png')
plt.show() 

# Wykres słupkowy
plt.figure(figsize=(6, 4)) 
width = 0.2  # Szerokość słupków 
x = np.arange(len(proby))  # Pozycje próbek na osi X 

# Rysowanie słupków dla każdego genu obok siebie (poprawiona logika)
plt.bar(x - width, ekspresja[0], width, label='GenA', color='skyblue')
plt.bar(x,         ekspresja[1], width, label='GenB', color='salmon')
plt.bar(x + width, ekspresja[2], width, label='GenC', color='lightgreen')

plt.xticks(x, proby)  # Etykiety osi X ustawione centralnie pod grupami
plt.title('Wykres słupkowy ekspresji genów w próbkach') 
plt.xlabel('Próbki') 
plt.ylabel('Ekspresja') 
plt.legend(title="Geny") 
plt.savefig('ekspresja_genow_wykres_slupkowy.png')
plt.show() 

# Wykres rozrzutu (GenA i GenB) 
plt.figure(figsize=(6, 4)) 
plt.scatter(ekspresja[0], ekspresja[1], color='green', marker='x') 
plt.title('Wykres rozrzutu ekspresji GenA i GenB') 
plt.xlabel('Ekspresja GenA') 
plt.ylabel('Ekspresja GenB') 
plt.grid(True) 
plt.savefig('ekspresja_genow_wykres_rozrzutu.png')
plt.show() 

print("Wykresy zostały wygenerowane i zapisane jako pliki .png")