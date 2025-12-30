# -*- coding: utf-8 -*-
"""
Created on Sat Dec 27 15:11:23 2025

@author: kacpe
"""

'''Korzystając z fragmentów kodu znajdujących się powyżej utwórz własny program minimum o następujących 
cechach: 
● Utwórz DataFrame: 
● Zbuduj DataFrame o nazwie df na podstawie poniższych danych: 
dane = { 
    'Gen': ['GenA', 'GenB', 'GenC', 'GenD'], 
    'Proba1': [5.1, 2.3, np.nan, 4.4], 
    'Proba2': [3.2, 4.5, 3.9, np.nan], 
    'Proba3': [6.3, 5.6, np.nan, 6.6] 
} 
● Upewnij się, że DataFrame zawiera zarówno identyfikatory genów, jak i wartości ekspresji w 
trzech próbkach. 
● Praca z brakującymi danymi: 
○ Sprawdź, które wartości w DataFrame są brakujące (NaN), i wyświetl wynik. 
○ Usuń wszystkie wiersze z brakującymi danymi i wyświetl nowy DataFrame. 
○ Uzupełnij brakujące dane za pomocą średnich wartości dla każdej kolumny (Próbki 1, 2, 3) i 
wyświetl wynikowy DataFrame. 
● Operacje na danych: 
○ Wyciągnij dane dotyczące genu GenA i wyświetl je. 
○ Oblicz średnią ekspresję genów dla każdej z próbek i wyświetl wynik. 
○ Filtrowanie: Wyświetl wszystkie geny, których ekspresja w próbce 1 wynosi więcej niż 4. 
● Eksport danych:
○ Zapisz wynikowy DataFrame (po uzupełnieniu brakujących wartości) do pliku CSV o nazwie 
wynik.csv bez indeksów. 
'''
import pandas as pd
import numpy as np

dane = { 
    'Gen': ['GenA', 'GenB', 'GenC', 'GenD'], 
    'Proba1': [5.1, 2.3, np.nan, 4.4], 
    'Proba2': [3.2, 4.5, 3.9, np.nan], 
    'Proba3': [6.3, 5.6, np.nan, 6.6] 
}

#Tworzymy obiekt DataFrame
df = pd.DataFrame(dane)


print("Tabela ekspresji genów (DataFrame):")
print(df)

'''
Praca z brakującymi danymi: 
○ Sprawdź, które wartości w DataFrame są brakujące (NaN), i wyświetl wynik. 
○ Usuń wszystkie wiersze z brakującymi danymi i wyświetl nowy DataFrame. 
○ Uzupełnij brakujące dane za pomocą średnich wartości dla każdej kolumny (Próbki 1, 2, 3) i 
wyświetl wynikowy DataFrame. 
'''
#Sprawdzanie, które wartości są brakujące 
print(df.isnull()) 
 
# Usunięcie wierszy z brakującymi danymi 
df_bez_nan = df.dropna() 
print("DataFrame bez brakujących wartości:\n", df_bez_nan) 
 
# Uzupełnienie brakujących danych za pomocą średniej 
df_uzupelnione = df.fillna(df[['Proba1', 'Proba2', 'Proba3']].mean()) 
print("DataFrame z uzupełnionymi brakami:\n", df_uzupelnione) 

'''
● Operacje na danych: 
○ Wyciągnij dane dotyczące genu GenA i wyświetl je. 
○ Oblicz średnią ekspresję genów dla każdej z próbek i wyświetl wynik. 
○ Filtrowanie: Wyświetl wszystkie geny, których ekspresja w próbce 1 wynosi więcej niż 4. 
'''

#Wyciągamy dane dot Genu A i je wywietlamy
gen_a_dane = df[df['Gen'] == 'GenA']
print("\nDane dotyczące genu GenA:", gen_a_dane)



# Obliczamy średnią 
srednia_ekspresja = df[['Proba1', 'Proba2', 'Proba3']].mean()
print("\nŚrednia ekspresja dla każdej próbki:", srednia_ekspresja)


# Tworzymy filtr, który wybiera tylko wiersze spełniające warunek
geny_ponad_4 = df[df['Proba1'] > 4]
print("\nGeny z ekspresją w Próbie 1 większą niż 4:", geny_ponad_4)


'''
Eksport danych:
○ Zapisz wynikowy DataFrame (po uzupełnieniu brakujących wartości) do pliku CSV o nazwie 
wynik.csv bez indeksów
'''

#Zapis danych do pliku CSV 
df.to_csv('wynik.csv', index=False) 
















