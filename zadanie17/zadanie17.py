# -*- coding: utf-8 -*-
"""
Created on Sat Dec 27 15:13:32 2025

@author: kacpe
"""

'''
Korzystając z fragmentów kodu znajdujących się powyżej utwórz własny program minimum o następujących 
cechach: 
● Pobierz dwie sekwencje nukleotydowe z bazy danych GenBank za pomocą identyfikatorów JX669568 
oraz JX669571. 
● Zapisz obie sekwencje do pliku w formacie FASTA. 
● Wczytaj zapisany plik FASTA i porównaj obie sekwencje ze sobą, używając algorytmu 
Needleman-Wunsch do dopasowania globalnego. 
● Wyświetl wynik najlepszego dopasowania oraz jego punktację. 
'''
from Bio import Entrez, SeqIO, Align


Entrez.email = "kacper.jaskowski03@gmail.com"  

#Identyfikatory sekwencji
ids = ["JX669568", "JX669571"]

# Pobranie sekwencji z bazy GenBank
handle = Entrez.efetch(db="nucleotide", id=ids, rettype="fasta", retmode="text")
sekwencje_raw = handle.read()
handle.close()

#Zapisanie sekwencji do pliku FASTA
nazwa_pliku = "sekwencje_genbank.fasta"
with open(nazwa_pliku, "w") as f:
    f.write(sekwencje_raw)
print(f"Sekwencje zostały zapisane w pliku: {nazwa_pliku}")

#Wczytanie zapisanych sekwencji 
records = list(SeqIO.parse(nazwa_pliku, "fasta"))
seq1 = records[0].seq
seq2 = records[1].seq

#Porównanie sekwencji algorytmem Needleman-Wunsch (global alignment)
aligner = Align.PairwiseAligner()
aligner.mode = 'global'

# Wykonanie dopasowania
alignments = aligner.align(seq1, seq2)
best_alignment = alignments[0]

#Wyświetlenie wyników
print("WYNIK DOPASOWANIA")
print(f"Punktacja (Score): {best_alignment.score}")

print("\nFragment najlepszego dopasowania:")
print(format(best_alignment, "psl")[:500] + "...") # Wyświetla pierwsze 500 znaków formatu psl