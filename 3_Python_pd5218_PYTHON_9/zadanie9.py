# -*- coding: utf-8 -*-
"""
Created on Fri Dec 26 19:48:01 2025

@author: kacpe
"""

'''
Korzystając z fragmentów kodu znajdujących się powyżej utwórz własny program minimum o następujących 
cechach: 
● Utwórz zbiór zawierający unikalne elementy oraz słownik, w którym kluczami są nazwy genów, a 
wartościami ich funkcje. 
● Dodaj nowy element do zbioru oraz nową parę klucz-wartość do słownika. 
● Sprawdź, czy określony element istnieje w zbiorze oraz czy klucz znajduje się w słowniku, korzystając z 
operatora in. 
● Usuń jeden z elementów ze zbioru, korzystając z metody remove() lub discard(). 
● Wyświetl zawartość słownika: klucze oraz wartości za pomocą iteracji pętli for. 
● Skorzystaj z instrukcji warunkowej if-else, aby sprawdzić długość zbioru. Jeśli zawiera więcej niż 3 
elementy, wydrukuj odpowiedni komunikat. 
● Skorzystaj z instrukcji warunkowej, aby sprawdzić, czy określony klucz istnieje w słowniku i jeśli tak, 
wyświetl jego wartość. 
● Przeprowadź operację łączenia zbiorów (za pomocą metody union()), a następnie wydrukuj wynik. 
'''

'''Utwórz zbiór zawierający unikalne elementy oraz słownik, w którym kluczami są nazwy genów, a 
wartościami ich funkcje'''

seq_list = set(['A', 'T', 'G', 'C', 'A', 'T', 'G', 'G']) #tworzy zbiór, czyli strukturę danych zawierającą tylko unikalne elementy, bez duplikatów
print(seq_list) #{'A', 'G', 'T', 'C'}

geny_funkcje = {
    "BRCA1": "naprawa DNA przez rekombinację homologiczna",
    "TP53": "kontrola cyklu komórkowego i odpowiedź na uszkodzenia DNA",
    "HER2": "receptor kinazy tyrozynowej regulujący proliferację komórek",
    "EGFR": "sygnalizacja wzrostu i różnicowania komórek"
}


'''Dodaj nowy element do zbioru oraz nową parę klucz-wartość do słownika'''

seq_list.add('U')
print((seq_list)) #{'U', 'C', 'T', 'A', 'G'}

geny_funkcje["KRAS"] = "regulacja sygnalizacji RAS i proliferacji komórkowej"
print(geny_funkcje.keys())       # Wyświetli listę kluczy 
print(geny_funkcje.values())     # Wyświetli listę wartości 
print(geny_funkcje.items())      # Wyświetli listę par klucz-wartość

'''Sprawdź, czy określony element istnieje w zbiorze oraz czy klucz znajduje się w słowniku, korzystając z 
operatora in'''

if 'KRAS' in geny_funkcje:
    print("KRAS jest w słowniku:", geny_funkcje['KRAS'])
    
if 'A' in seq_list:
    print("\'A\' znajduje się w zbiorze")
else:
    print("\'A\' nie znajduje się w zbiorze")
    
    
if 'F' in seq_list:
    print("\'F\' znajduje się w zbiorze")
else:
    print("\'F\' nie znajduje się w zbiorze")
    
'''Usuń jeden z elementów ze zbioru, korzystając z metody remove() lub discard()'''

seq_list.remove('A')
print(seq_list) #jak użyjemy remove do usunięcia czegos czego nie ma to wyskoczy nam błąd, a jak użyjemy discard to nic sie nie stanie

'''Wyświetl zawartość słownika: klucze oraz wartości za pomocą iteracji pętli for'''

for klucz, wartosc in geny_funkcje.items(): 
    print(f"{klucz}: {wartosc}") 


'''Skorzystaj z instrukcji warunkowej if-else, aby sprawdzić długość zbioru. Jeśli zawiera więcej niż 3 
elementy, wydrukuj odpowiedni komunikat'''

dlugosc_seq = len(seq_list)
if dlugosc_seq > 3:
    print("Zbiór ma wartoć większą od 3")
elif dlugosc_seq == 3:
    print("zbiór ma wartosć równą 3")
else:
    print("Zbiór ma wartosć mniejsza od 3")

'''Skorzystaj z instrukcji warunkowej, aby sprawdzić, czy określony klucz istnieje w słowniku i jeśli tak, 
wyświetl jego wartość'''

if 'HER2' in geny_funkcje:
    print("HER2 jest w słowniku:", geny_funkcje['HER2'])
else:
    print("Tego klucza nie ma w słowniku")


'''Przeprowadź operację łączenia zbiorów (za pomocą metody union()), a następnie wydrukuj wynik'''
zbior_1 = set(['1','2','3'])
zbior_2 = set(['2','4','6'])
zbior_3 = set (['kot','pies','slon'])
zbior_4 = zbior_1.union(zbior_2, zbior_3)
print(zbior_4)




















