# -*- coding: utf-8 -*-
"""
Created on Thu Dec 18 23:10:37 2025

@author: kacpe
"""

'''
Korzystając z fragmentów kodu znajdujących się powyżej utwórz własny program minimum o następujących 
cechach: 
● Zdefiniuj zmienne zawierające przykładowe sekwencje DNA. 
● Użyj operacji konkatenacji do połączenia dwóch sekwencji DNA w jedną dłuższą sekwencję. 
● Wytnij fragment tej sekwencji za pomocą string slicing. 
● Skorzystaj z co najmniej dwóch metod na łańcuchach znaków (np. count(), find(), replace() itp.) do 
analizy sekwencji. 
● Zformatuj wynik, używając przynajmniej jednej z metod formatowania łańcuchów (np. f-string, format() 
lub %). 
● Użyj znaku ucieczki, np. nowej linii \n lub tabulatora \t, aby poprawnie wyświetlić sformatowany wynik. 
'''

seq_1 = 'AACGGC'
seq_2 = 'TTCAGGT'
seq_3 = 'AGCCA'

'''Użyj operacji konkatenacji do połączenia dwóch sekwencji DNA w jedną dłuższą sekwencję.'''

seq_1_2 = seq_1 + seq_2
print(seq_1_2)

'''Wytnij fragment tej sekwencji za pomocą string slicing'''

fragm_seq_1_2 = seq_1_2[1:6:2]  #wycinam od indeksu 1 do indeksu 6 co 2 wartosc z listy
print(fragm_seq_1_2) 

'''Skorzystaj z co najmniej dwóch metod na łańcuchach znaków (np. count(), find(), replace() itp.) do 
analizy sekwencji'''

liczba_adenin_2 = seq_2.count("A")
print("count('A'):", liczba_adenin_2)   #obliczenie ilosci adenin w sekwencji

pozycja_CAG_seq_2 = seq_2.find("CAG")
print("count('CAG'):", pozycja_CAG_seq_2)   #pokazuje pozycje na której w sekwencji zaczyna sie CAG

seq_do_analizy = seq_2.isalpha() and seq_2.isupper() and set(seq_2) <= {"A", "C", "T", "G"}
print("sekwencja nadaje sie do analizy:", seq_do_analizy) #sprawdzenie czy zmienna sklada sie tylko z liter, czy sa one duże i czy sa nimi A. C. T lub G

'''Zformatuj wynik, używając przynajmniej jednej z metod formatowania łańcuchów (np. f-string, format() lub %)'''

opis_f = f"W genie {seq_2} wykryto: \n\t{liczba_adenin_2} reszty adeninowe \na kodon \"CAG\" znajduje sie: \n\tna pozycji {pozycja_CAG_seq_2}"
print(opis_f)

