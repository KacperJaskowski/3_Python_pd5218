# -*- coding: utf-8 -*-
"""
Created on Tue Jan  6 21:23:04 2026

@author: kacpe
"""

import os
from Bio import Entrez
import matplotlib.pyplot as plt
from collections import Counter
import subprocess
from io import StringIO
from Bio import AlignIO, SeqIO
from Bio.Seq import Seq
from Bio.SeqRecord import SeqRecord
from Bio.Blast import NCBIWWW, NCBIXML

# --- 1. KONFIGURACJA ---
user_data_file = "user_data.txt"
if os.path.exists(user_data_file):
    with open(user_data_file, "r") as f:
        lines = f.readlines()
        user_email = lines[0].strip()
        user_api_key = lines[1].strip()
else:
    user_email = input("Podaj swój email: ")
    user_api_key = input("Podaj swój NCBI API Key: ")
    with open(user_data_file, "w") as f:
        f.write(f"{user_email}\n{user_api_key}")

Entrez.email = user_email
Entrez.api_key = user_api_key

# --- 2. WYSZUKIWANIE W GENBANK (Nucleotide) ---
tax_id = input("Podaj TaxID gatunku poszukiwanego gatunku: ")

# Szukamy w bazie nucleotide, ograniczając się do konkretnego TaxID
search_term = f"txid{tax_id}[Taxonomy ID]"

print(f"Przeszukuję GenBank dla TaxID {tax_id}...")
handle = Entrez.esearch(db="nucleotide", term=search_term, retmax=500) 
record = Entrez.read(handle)
handle.close()

id_list = record["IdList"]
total_count = record["Count"]

print(f"Znaleziono łącznie {total_count} rekordów sekwencji.")

# --- 3. ANALIZA NAJCZĘSTSZYCH GENÓW ---
print("Pobieram szczegóły rekordów, aby zliczyć geny...")
if not id_list:
    print("Brak wyników.")
else:
    # Pobieramy podsumowania (esummary), aby wyciągnąć nazwy genów
    handle = Entrez.esummary(db="nucleotide", id=",".join(id_list))
    summaries = Entrez.read(handle)
    handle.close()

    gene_names = []
    for summary in summaries:
        # Próbujemy wyciągnąć symbol genu z opisu lub pola 'Caption'
        # W GenBank nazwa genu często jest w nawiasie lub tytule
        title = summary['Title']
        # Prosty regex lub szukanie wzorca (często gen jest podany w tytule)
        if "gene=" in title:
            gene = title.split("gene=")[1].split("]")[0]
            gene_names.append(gene)
        elif "(" in title and ")" in title:
            # Często format: "Homo sapiens hemoglobin subunit beta (HBB)..."
            gene = title.split("(")[-1].split(")")[0]
            gene_names.append(gene)

    # Liczenie wystąpień
    counts = Counter(gene_names)
    most_common = counts.most_common(10)

    # --- 4. WIZUALIZACJA ---
    if most_common:
        names, values = zip(*most_common)
        plt.figure(figsize=(10, 6))
        plt.bar(names, values, color='skyblue')
        plt.xlabel('Symbol Genu')
        plt.ylabel('Liczba rekordów w próbie')
        plt.title(f'Top 10 najczęściej występujących genów w GenBank (TaxID {tax_id})')
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.show()
    else:
        print("Nie udało się jednoznacznie zidentyfikować nazw genów w pobranych rekordach.")
        
# --- 5. MOST COMMON GENE--- 
# Zakładamy, że 'most_common' to lista krotek [('Symbol', Liczba), ...] z poprzedniego kroku
if most_common:
    top_gene_symbol = most_common[0][0]  # Nazwa genu, który wystąpił najczęściej
    print(f"\n--- Pobieranie sekwencji dla najczęstszego genu: {top_gene_symbol} ---")

    fasta_search_term = f"{top_gene_symbol}[Gene Name] AND txid{tax_id}[Taxonomy ID]"

    # Wyszukiwanie ID dla tego konkretnego genu
    handle = Entrez.esearch(db="nucleotide", term=fasta_search_term, retmax=10) 
    fasta_record = Entrez.read(handle)
    handle.close()

    fasta_ids = fasta_record["IdList"]
    
    if fasta_ids:
        print(f"Znaleziono {len(fasta_ids)} sekwencji. Rozpoczynam pobieranie...")

        handle = Entrez.efetch(db="nucleotide", id=",".join(fasta_ids), rettype="fasta", retmode="text")
        fasta_data = handle.read()
        handle.close()

        # Zapis do pliku
        filename = f"sekwencje_{top_gene_symbol}_{tax_id}.fasta"
        with open(filename, "w") as f:
            f.write(fasta_data)
        
        print(f"Sekwencje zostały zapisane w pliku: {filename}")
    else:
        print("Nie znaleziono sekwencji dla tego symbolu w bazie Nucleotide.")
else:
    print("Brak danych do pobrania.")  
    


# --- 7. DOPASOWANIE MAFFT ---
if fasta_ids and os.path.exists(filename):
    print(f"\n--- Uruchamianie MAFFT dla pliku: {filename} ---")
    
    try:
        # Uruchomienie MAFFT przez subprocess
        # --auto wybiera optymalną strategię dopasowania
        # Wynik odbieramy przez potok (stdout)
        result = subprocess.run(
            [r"C:\Users\kacpe\Desktop\BioInf PJATK\mafft\mafft-7.526-win64-signed\mafft-win\mafft.bat", "--auto", filename], # r przed cudzysłowem jest ważne!
            capture_output=True,
            text=True,
            check=True
        )
        # Wczytanie dopasowania
        alignment = AlignIO.read(StringIO(result.stdout), "fasta")
        alignment_len = alignment.get_alignment_length()
        
        # --- 8. GENEROWANIE KONSENSUSU ---
        consensus_list = []
        threshold = 0.5  # Próg większości (50%)
        
        for i in range(alignment_len):
            # Pobierz i-tą kolumnę z dopasowania
            column = alignment[:, i]
            
            # Zlicz wystąpienia nukleotydów w kolumnie
            counts = Counter(column)
            # Pobierz najczęstszy znak i jego liczbę wystąpień
            most_common_char, count = counts.most_common(1)[0]
            
            # Jeśli najczęstszy znak przekracza próg, dodaj go, w przeciwnym razie daj 'N'
            if count / len(column) >= threshold:
                consensus_list.append(most_common_char)
            else:
                consensus_list.append('N')
        
        consensus_str = "".join(consensus_list)
        
        # Tworzenie obiektu SeqRecord
        consensus_record = SeqRecord(
            Seq(consensus_str),
            id=f"Consensus_{top_gene_symbol}",
            description=f"Consensus based on {len(alignment)} sequences (threshold={threshold})"
        )
        
        # Zapis plików
        AlignIO.write(alignment, "alignment_results.fasta", "fasta")
        
        # Zapisz sam konsensus
        consensus_filename = "consensus.fasta"
        with open(consensus_filename, "w") as out_handle:
            SeqIO.write(consensus_record, out_handle, "fasta")
            
        print(f"Sekwencja konsensusowa zapisana w: {consensus_filename}")
        print("Pełne dopasowanie (MSA) zapisano w: alignment_results.fasta")

    except FileNotFoundError:
        print("Błąd: Nie znaleziono programu MAFFT. Sprawdź ścieżkę do pliku .bat")
    except subprocess.CalledProcessError as e:
        print(f"Błąd podczas pracy MAFFT: {e.stderr}")
    except Exception as e:
        print(f"Wystąpił nieoczekiwany błąd: {e}")
        

# --- 9. URUCHAMIANIE BLAST (NCBI) ---
if 'consensus_record' in locals():
    print(f"\n--- Uruchamianie BLAST dla sekwencji konsensusowej: {consensus_record.id} ---")

    try:
        # Wysłanie zapytania BLAST (program: blastn, baza: nt)
        # hitlist_size=10 ogranicza wyniki do 10 najlepszych trafień
        result_handle = NCBIWWW.qblast("blastn", "nt", consensus_record.seq, hitlist_size=10)
        
        # Zapisanie surowego wyniku XML do pliku 
        blast_xml_file = "blast_results.xml"
        with open(blast_xml_file, "w") as out_file:
            blast_results_content = result_handle.read()
            out_file.write(blast_results_content)
        
        # Ponowne otwarcie zapisanego wyniku do parsowania
        # (NCBIWWW.qblast zwraca strumień, który po przeczytaniu .read() jest "pusty")
        with open(blast_xml_file, "r") as result_file:
            blast_records = NCBIXML.parse(result_file)
            
            # Wyświetlanie i wizualizacja wyników
            print("\n" + "="*50)
            print(f"{'TOP BLAST HITS':^50}")
            print("="*50)
            print(f"{'Tytuł (Opis)':<70} | {'E-value':<10} | {'Ident. %':<10}")
            print("-" * 95)

            # Przetwarzanie rekordów (zazwyczaj mamy jeden dla jednej sekwencji zapytania)
            for blast_record in blast_records:
                for alignment in blast_record.alignments:
                    for hsp in alignment.hsps:
                        # Obliczanie procentu identyczności
                        identity = (hsp.identities / hsp.align_length) * 100
                        

                        title = (alignment.title[:70] + '..') if len(alignment.title) > 70 else alignment.title
                        
                        print(f"{title:<70} | {hsp.expect:<10.2e} | {identity:<10.2f}%")

            print("-" * 95)
            print(f"Pełne wyniki BLAST zostały zapisane w formacie XML w pliku: {blast_xml_file}")

    except Exception as e:
        print(f"Wystąpił błąd podczas odpytywania BLAST: {e}")
else:
    print("Brak sekwencji konsensusowej do przesłania do BLAST.")
        
        