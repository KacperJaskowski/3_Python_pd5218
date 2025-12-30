# -*- coding: utf-8 -*-
"""
Created on Fri Dec 26 16:50:12 2025

@author: kacpe
"""

'''
Korzystając z fragmentów kodu znajdujących się powyżej utwórz własny program minimum o następujących 
cechach: 
● Utwórz listę zawierającą elementy: ['A', 'T', 'G', 'C', 'A', 'T', 'G', 'G'] oraz krotkę zawierającą zasady 
azotowe: ('Adenina', 'Tymina', 'Cytozyna', 'Guanina'). 
● Wydrukuj pierwszy i ostatni element listy oraz krotki, używając odpowiednich indeksów. 
● Zmodyfikuj jeden z elementów listy, przypisując mu nową wartość. Zwróć uwagę, że krotki są 
niemutowalne i tego nie można zrobić. 
● Dodaj element na końcu listy za pomocą metody append(). 
● Skorzystaj z pętli for, aby przejść przez wszystkie elementy zarówno listy, jak i krotki, i je wydrukować. 
● Skorzystaj z list comprehension, aby utworzyć nową listę na podstawie istniejącej. 
'''

seq_list = ['A', 'T', 'G', 'C', 'A', 'T', 'G', 'G']
aminokwasy = ('Adenina', 'Tymina', 'Cytozyna', 'Guanina')

'''Wydrukuj pierwszy i ostatni element listy oraz krotki, używając odpowiednich indeksów'''

print(seq_list[0], seq_list[-1])
print(aminokwasy[0], aminokwasy[-1])

'''Zmodyfikuj jeden z elementów listy, przypisując mu nową wartość. Zwróć uwagę, że krotki są 
niemutowalne i tego nie można zrobić'''

print(f"'sekwencja przed modyfikacją:'{seq_list}")

seq_list.insert(2, 'A')

print(f"'sekwencja po modyfikacji:'{seq_list}")

'''Dodaj element na końcu listy za pomocą metody append()'''

seq_list.append('C')
print(f"'sekwencja po dodaniu jednego nukleotydu na koncu:'{seq_list}")

'''Skorzystaj z pętli for, aby przejść przez wszystkie elementy zarówno listy, jak i krotki, i je wydrukować'''

for aminokwas in aminokwasy:
    print(aminokwas)
    
for zasada_azotowa in seq_list:
    print(zasada_azotowa)
    
'''Skorzystaj z list comprehension, aby utworzyć nową listę na podstawie istniejącej'''

pirymidyny = [nukleotyd for nukleotyd in seq_list if nukleotyd in ['C', 'T']] #nukleotydy zposrod nukleotydów w seq_list sa wypisane jesli jest to C albo T
                                                                              #na poczatku trzeba wypisac argument a dopiero potem skad go wziac 