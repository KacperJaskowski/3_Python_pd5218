# -*- coding: utf-8 -*-
"""
Created on Sat Dec 27 14:05:07 2025

@author: kacpe
"""

'''
Korzystając z fragmentów kodu znajdujących się powyżej utwórz własny program minimum o następujących 
cechach: 
● Utwórz klasę Organizm: 
    ○ Klasa powinna mieć dwa atrybuty: nazwa i rodzaj. Zaimplementuj konstruktor (__init__), który 
przyjmie te atrybuty.
    ○ Dodaj metodę opisz, która zwróci opis organizmu zawierający jego nazwę i rodzaj. 
● Utwórz klasę Bakteria, która dziedziczy po klasie Organizm: 
    ○ Dodaj atrybut kształt w konstruktorze klasy Bakteria. 
    ○ Dodaj metodę opisz, która będzie rozszerzała metodę opisz z klasy Organizm, aby zawierała 
dodatkową informację o kształcie bakterii. 
● Dodaj metodę statyczną: 
    ○ Dodaj do klasy Organizm metodę statyczną transkrybuj, która przyjmie sekwencję DNA i 
zamieni "T" na "U" (czyli zamieni DNA na RNA). 
● Przetestuj: 
    ○ Utwórz kilka instancji klasy Bakteria i wywołaj dla nich metodę opisz. 
    ○ Użyj metody statycznej transkrybuj na dowolnej sekwencji DNA.
'''
'''Utwórz klasę Organizm: 
    ○ Klasa powinna mieć dwa atrybuty: nazwa i rodzaj. Zaimplementuj konstruktor (__init__), który 
przyjmie te atrybuty.
    ○ Dodaj metodę opisz, która zwróci opis organizmu zawierający jego nazwę i rodzaj'''
    
class Organizm:
    def __init__(self, nazwa, rodzaj, sekwencja=None):
        self.nazwa = nazwa
        self.rodzaj = rodzaj
        self.sekwencja = sekwencja

    def opisz(self):
        return f"Nazwa: {self.nazwa}\nRodzaj: {self.rodzaj}"


    @staticmethod #Dodaj do klasy Organizm metodę statyczną transkrybuj, która przyjmie sekwencję DNA i  zamieni "T" na "U" (czyli zamieni DNA na RNA)
    def transkrybuj(sekwencja_dna):
        return sekwencja_dna.replace("T", "U")
'''
Utwórz klasę Bakteria, która dziedziczy po klasie Organizm: 
    ○ Dodaj atrybut kształt w konstruktorze klasy Bakteria. 
    ○ Dodaj metodę opisz, która będzie rozszerzała metodę opisz z klasy Organizm, aby zawierała 
dodatkową informację o kształcie bakterii
'''
class Bakteria(Organizm):
    def __init__(self, nazwa, rodzaj, kształt, sekwencja=None): #Dodalem none tu i w klasie matce, żeby raktować tę opcję jako opcjonalną, jesli bym tego nie zrobil to wyskoczylby blad
        super().__init__(nazwa, rodzaj, sekwencja)              #Argument opcjonalny ZAWSZE musi byc na koncu
        self.kształt = kształt

    def opisz(self): #jesli jest sekwencja to też ja wypisze
        seq_info = f"\nSekwencja: {self.sekwencja}" if self.sekwencja else ""
        return f"{super().opisz()}\nKształt: {self.kształt}{seq_info}"

bakteria1 = Bakteria("Escherichia coli", "Bakteria", "pałeczka", "ATGCGT")
bakteria2 = Bakteria("Staphylococcus aureus", "Bakteria", "ziarenkowiec")
bakteria3 = Bakteria("Vibrio cholerae", "Bakteria", "przecinkowiec", "GGGTTTAAA")

print(bakteria1.opisz())
print(bakteria2.opisz())
print(bakteria3.opisz())

dna = "TACGATCGATT"
rna_wynik = Organizm.transkrybuj(dna)

print(f"DNA: {dna}")
print(f"RNA: {rna_wynik}")




