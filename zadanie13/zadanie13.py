# -*- coding: utf-8 -*-
"""
Created on Sat Dec 27 15:08:26 2025

@author: kacpe
"""

'''
Korzystając z fragmentów kodu znajdujących się powyżej utwórz własny program minimum o następujących 
cechach: 
● Utwórz własny moduł o nazwie biologia.py, który będzie zawierał dwie funkcje: 
○ opis_komorki() – funkcja zwróci tekst: "Komórka to podstawowa jednostka życia". 
○ licz_nukleotydy(sekwencja) – funkcja przyjmie jako argument sekwencję DNA (ciąg znaków) i 
zwróci liczbę każdego typu nukleotydu (A, T, C, G), korzystając z modułu collections.Counter. 
● Użyj modułu os do utworzenia katalogu o nazwie "dane_bio", a następnie: 
○ W tym katalogu utwórz plik nukleotydy.txt, do którego zapiszesz wyniki z funkcji licz_nukleotydy, 
która zliczy nukleotydy w przykładowej sekwencji DNA: "AGCTTAGCTAAGGCT". 
● Użyj modułu datetime do zapisu aktualnej daty i czasu utworzenia pliku w pliku nukleotydy.txt. 
● Zaimportuj i użyj modułów biologia, os oraz datetime w swoim głównym programie, aby: 
○ Wyświetlić wynik działania funkcji opis_komorki(). 
○ Zapisać liczbę nukleotydów i aktualny czas utworzenia pliku do pliku nukleotydy.txt. 
'''
'''
Zaimportuj i użyj modułów biologia, os oraz datetime w swoim głównym programie, aby: 
○ Wyświetlić wynik działania funkcji opis_komorki(). 
○ Zapisać liczbę nukleotydów i aktualny czas utworzenia pliku do pliku nukleotydy.txt. 
'''

import biologia

print(biologia.opis_komorki())

sekwencja = "AGCTTAGCTAAGGCT"
biologia.analizuj_i_zapisz_sekwencje(sekwencja)



