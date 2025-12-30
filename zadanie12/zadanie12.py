# -*- coding: utf-8 -*-
"""
Created on Sat Dec 27 15:05:59 2025

@author: kacpe
"""

'''
Korzystając z fragmentów kodu znajdujących się powyżej utwórz własny program minimum o następujących 
cechach: 
● Odczyt danych z pliku: 
○ Program powinien otworzyć plik tekstowy zawierający sekwencje DNA (np. sekwencje.txt) i 
odczytać jego zawartość. 
○ Jeśli plik nie istnieje, program powinien obsłużyć ten błąd (FileNotFoundError) i poinformować 
użytkownika o problemie. 
● Pobranie danych od użytkownika: 
○ Poproś użytkownika o podanie nowej sekwencji DNA, którą chciałby zapisać do pliku. 
○ Sekwencja musi zawierać jedynie litery A, T, C, G. Jeśli użytkownik poda inne znaki, zgłoś błąd 
(możesz stworzyć własny wyjątek, tak jak pokazano w przykładzie z 
NieprawidłowaSekwencjaDNA). 
● Zapis do pliku: 
○ Program powinien zapisać nową sekwencję DNA podaną przez użytkownika do pliku o nazwie 
nowa_sekwencja.txt. Jeśli plik już istnieje, nadpisz jego zawartość. 
'''

class NieprawidłowaSekwencjaDNA(Exception):
    """Wyjątek zgłaszany, gdy sekwencja zawiera znaki inne niż A, T, C, G."""
    pass

def main():
    try:
        with open("sekwencje.txt", "r") as plik_odczyt:
            zawartosc = plik_odczyt.read()
            print("Pomyślnie odczytano sekwencje z pliku 'sekwencje.txt':")
            print(zawartosc)
    except FileNotFoundError:
        print("BŁĄD: Plik 'sekwencje.txt' nie został znaleziony.")
    except Exception as e:
        print(f"Wystąpił nieoczekiwany błąd podczas odczytu: {e}")


    try:
        nowa_sekwencja = input("Podaj nową sekwencję DNA do zapisania: ").strip().upper()

        dozwolone_znaki = set("ATCG")
        for litera in nowa_sekwencja:
            if litera not in dozwolone_znaki:
                raise NieprawidłowaSekwencjaDNA(f"Niedozwolony znak: '{litera}'. Sekwencja może zawierać tylko A, T, C, G.")
        
        if not nowa_sekwencja:
            raise NieprawidłowaSekwencjaDNA("Sekwencja nie może być pusta!")

        with open("nowa_sekwencja.txt", "w") as plik_zapis:
            plik_zapis.write(nowa_sekwencja)
        
        print(f"Sukces! Sekwencja '{nowa_sekwencja}' została zapisana do pliku 'nowa_sekwencja.txt'.")

    except NieprawidłowaSekwencjaDNA as e:
        print(f"BŁĄD WALIDACJI: {e}")
    except Exception as e:
        print(f"Wystąpił błąd podczas zapisu: {e}")

if __name__ == "__main__":
    main()