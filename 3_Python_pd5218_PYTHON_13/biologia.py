# -*- coding: utf-8 -*-
"""
Created on Mon Dec 29 22:26:42 2025

@author: kacpe
"""
'''
Utwórz własny moduł o nazwie biologia.py, który będzie zawierał dwie funkcje: 
○ opis_komorki() – funkcja zwróci tekst: "Komórka to podstawowa jednostka życia". 
○ licz_nukleotydy(sekwencja) – funkcja przyjmie jako argument sekwencję DNA (ciąg znaków) i 
zwróci liczbę każdego typu nukleotydu (A, T, C, G), korzystając z modułu collections.Counter. 
● Użyj modułu os do utworzenia katalogu o nazwie "dane_bio", a następnie: 
○ W tym katalogu utwórz plik nukleotydy.txt, do którego zapiszesz wyniki z funkcji licz_nukleotydy, 
która zliczy nukleotydy w przykładowej sekwencji DNA: "AGCTTAGCTAAGGCT". 
● Użyj modułu datetime do zapisu aktualnej daty i czasu utworzenia pliku w pliku nukleotydy.txt. 
'''
import os
from collections import Counter
from datetime import datetime

'''
Utwórz własny moduł o nazwie biologia.py, który będzie zawierał dwie funkcje: 
○ opis_komorki() – funkcja zwróci tekst: "Komórka to podstawowa jednostka życia". 
○ licz_nukleotydy(sekwencja) – funkcja przyjmie jako argument sekwencję DNA (ciąg znaków) i 
zwróci liczbę każdego typu nukleotydu (A, T, C, G), korzystając z modułu collections.Counter.
'''

def opis_komorki():
    return "Komórka to podstawowa jednostka życia"

def licz_nukleotydy(sekwencja):
    return Counter(sekwencja.upper())

'''
Użyj modułu os do utworzenia katalogu o nazwie "dane_bio", a następnie: 
○ W tym katalogu utwórz plik nukleotydy.txt, do którego zapiszesz wyniki z funkcji licz_nukleotydy, 
która zliczy nukleotydy w przykładowej sekwencji DNA: "AGCTTAGCTAAGGCT". 
Użyj modułu datetime do zapisu aktualnej daty i czasu utworzenia pliku w pliku nukleotydy.txt. 
'''


def analizuj_i_zapisz_sekwencje(sekwencja_testowa):
    
    nowy_katalog = "dane_bio"
    if not os.path.exists(nowy_katalog):
        os.mkdir(nowy_katalog)
        print(f"Katalog '{nowy_katalog}' został utworzony.")

    wyniki_liczenia = licz_nukleotydy(sekwencja_testowa)
    teraz = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    sciezka_do_pliku = os.path.join(nowy_katalog, "nukleotydy.txt")

    with open(sciezka_do_pliku, 'w', encoding="utf-8") as plik:
        plik.write(f"Data utworzenia: {teraz}\n")
        plik.write(f"Wyniki dla sekwencji: {sekwencja_testowa}\n")

        for nukleotyd, liczba in wyniki_liczenia.items():
            plik.write(f"{nukleotyd}: {liczba}\n")
    
    print(f"Wyniki zostały zapisane w pliku '{sciezka_do_pliku}'.")