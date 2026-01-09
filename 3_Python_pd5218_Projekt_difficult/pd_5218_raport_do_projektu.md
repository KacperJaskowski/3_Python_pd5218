```﻿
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
```

user_data_file = "user_data.txt": Program tworzy zmienną tekstową przechowującą nazwę pliku, w którym będą zapisane dane użytkownika.

if os.path.exists(user_data_file):: Funkcja sprawdza, czy plik o nazwie user_data.txt znajduje się w katalogu roboczym programu. Zwraca wartość logiczną Prawda lub Fałsz.

Jeśli plik zostanie znaleziony:

with open(user_data_file, "r") as f:: Otwiera plik w trybie odczytu ("r"). Konstrukcja with gwarantuje automatyczne zamknięcie pliku po zakończeniu operacji.

    lines = f.readlines(): Wczytuje całą zawartość pliku i dzieli ją na listę, gdzie każdy element to jedna linia tekstu.
    
    user_email = lines[0].strip(): Pobiera pierwszy element z listy (pierwszą linię), usuwa z niej znaki białe (np. spację lub znak nowej linii \n) i przypisuje do zmiennej.
    
    user_api_key = lines[1].strip(): Pobiera drugi element z listy (drugą linię), oczyszcza go i przypisuje do zmiennej.
    
Jeśli plik nie został znaleziony:

user_email = input(...) oraz user_api_key = input(...): Wyświetla prośbę w konsoli i zatrzymuje działanie programu do momentu, aż użytkownik wpisze dane z klawiatury.

with open(user_data_file, "w") as f:: Tworzy nowy plik user_data.txt i otwiera go w trybie zapisu ("w"). Jeśli plik o tej nazwie istniał, jego zawartość zostałaby nadpisana.

f.write(f"{user_email}\n{user_api_key}"): Zapisuje w pliku pobrany email i klucz API, rozdzielając je znakiem nowej linii (\n).

```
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
```
tax_id = input(...): Zatrzymuje działanie programu i pobiera od użytkownika numer identyfikacyjny taksonomii (TaxID). Jest to unikalny numer przypisany do konkretnego gatunku lub grupy organizmów w bazie NCBI.

search_term = f"txid{tax_id}[Taxonomy ID]": Tworzy ciąg znaków sformatowany zgodnie ze składnią zapytań NCBI. Użycie tagu [Taxonomy ID] instruuje wyszukiwarkę, aby przeszukała pole identyfikatora taksonomicznego, a nie np. tekst opisu sekwencji.

handle = Entrez.esearch(...): Inicjuje zapytanie do narzędzia Esearch. Parametry to:

    db="nucleotide": Określa docelową bazę danych (sekwencje nukleotydowe).
    
    term=search_term: Przekazuje przygotowane wcześniej zapytanie.
    
    retmax=500: Definiuje maksymalną liczbę identyfikatorów (UID), jakie serwer ma zwrócić w odpowiedzi (w tym przypadku limit to 500).
    
handle: Jest to obiekt strumienia (ang. file-like object), który przechowuje surową odpowiedź z serwera, zazwyczaj w formacie XML.

record = Entrez.read(handle): Funkcja ta analizuje strukturę XML otrzymaną z serwera i konwertuje ją na strukturę danych rozumianą przez Pythona (słownik oraz listy).

handle.close(): Zamyka połączenie sieciowe i zwalnia zasoby systemowe przypisane do strumienia danych

id_list = record["IdList"]: Wyciąga ze słownika listę unikalnych identyfikatorów (Accession Numbers/GI) dla sekwencji, które pasowały do zapytania. To są klucze, które w kolejnych krokach pozwolą pobrać pełne dane sekwencji.

total_count = record["Count"]: Pobiera informację o całkowitej liczbie rekordów znalezionych w bazie dla tego TaxID (może być ona większa niż limit retmax).

```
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
```
if not id_list:: Program sprawdza, czy lista identyfikatorów uzyskana w poprzednim kroku jest pusta. Jeśli tak, wyświetla komunikat o braku wyników i przerywa dalsze operacje w tym bloku

id=",".join(id_list): Metoda join łączy wszystkie elementy listy id_list w jeden ciąg znaków, rozdzielając je przecinkami. Jest to wymagany format dla zapytania URL do serwerów NCBI.

handle = Entrez.esummary(...): Inicjuje zapytanie do narzędzia Esummary. W przeciwieństwie do Esearch (który zwraca tylko ID), to narzędzie zwraca metadane rekordów (tzw. DocSums), takie jak tytuły, daty modyfikacji czy długości sekwencji.

summaries = Entrez.read(handle): Parsuje odpowiedź z serwera do listy słowników (każdy słownik reprezentuje jeden rekord).

Program iteruje przez każdy element w summaries i próbuje wyodrębnić nazwę genu z pola tekstowego Title za pomocą dwóch reguł:

Wariant A: Szukanie tagu gene=:

    if "gene=" in title:: Sprawdza, czy w tytule występuje jawne oznaczenie genu.
    
    split("gene=")[1].split("]")[0]: Dzieli tekst na części. Pobiera fragment znajdujący się po ciągu "gene=", a następnie odcina wszystko, co znajduje się po zamykającym nawiasie kwadratowym ]. Wynikiem jest czysta nazwa genu.
    
Wariant B: Szukanie nawiasów okrągłych:

    elif "(" in title and ")" in title:: Jeśli nie znaleziono tagu gene=, program szuka tekstu w nawiasach (standardowy format zapisu symbolu genu w tytule rekordu).
    
    split("(")[-1].split(")")[0]: Pobiera tekst z wnętrza ostatnich nawiasów okrągłych w tytule i dodaje go do listy gene_names.
    
```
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
```
if most_common:: Program sprawdza, czy lista most_common zawiera jakiekolwiek elementy. Jeśli lista jest pusta (nie znaleziono nazw genów), wykonany zostanie blok else
names, values = zip(*most_common): Ta linijka rozdziela listę krotek (np. [('GenA', 5), ('GenB', 3)]) na dwie osobne sekwencje.
names otrzymuje wszystkie pierwsze elementy (nazwy genów).

values otrzymuje wszystkie drugie elementy (liczniki wystąpień).

Operator * (rozpakowanie) przekazuje krotki jako osobne argumenty do funkcji zip

plt.figure(figsize=(10, 6)): Inicjalizuje obszar rysowania o szerokości 10 cali i wysokości 6 cali.

plt.bar(names, values, color='skyblue'): Generuje wykres słupkowy. Oś X to nazwy genów, oś Y to ich liczebność. Słupki otrzymują kolor jasnoniebieski.

plt.xlabel(...), plt.ylabel(...), plt.title(...): Przypisują tekstowe etykiety odpowiednio do osi poziomej, pionowej oraz nadają tytuł całemu wykresowi.

plt.xticks(rotation=45): Obraca etykiety na osi X (nazwy genów) o 45 stopni. Zapobiega to nakładaniu się tekstu przy długich nazwach.

plt.tight_layout(): Automatycznie koryguje marginesy wykresu, aby wszystkie etykiety i tytuły zmieściły się w oknie bez przycinania.

plt.show(): Renderuje gotowy obraz i wyświetla go w oknie graficznym lub interfejsie użytkownika.

else: print(...): Jeśli lista most_common była pusta, program pomija generowanie wykresu i wyświetla komunikat o braku danych do wizualizacji.

```
# --- 5. MOST COMMON GENE--- 
#Zakładamy, że 'most_common' to lista krotek [('Symbol', Liczba), ...] z poprzedniego kroku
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
```	 
top_gene_symbol = most_common[0][0]: Z listy krotek most_common (posortowanej malejąco według liczby wystąpień) program pobiera pierwszy element (indeks 0). Następnie z tej krotki wyciąga pierwszy element (indeks 0), czyli tekstowy symbol genu (np. "COI")

fasta_search_term = ...: Tworzy nowe, precyzyjne zapytanie do bazy NCBI. Łączy nazwę genu z tagiem [Gene Name] oraz identyfikator gatunku [Taxonomy ID] za pomocą operatora logicznego AND. Ma to na celu odfiltrowanie wyników tylko do konkretnego genu u konkretnego gatunku.

handle = Entrez.esearch(db="nucleotide", term=fasta_search_term, retmax=10): Program ponownie odpytuje bazę danych, ale tym razem zawęża wyniki do maksymalnie 10 rekordów (retmax=10) pasujących do ścisłego zapytania o gen

fasta_ids = fasta_record["IdList"]: Wyodrębnia listę unikalnych identyfikatorów (UID) dla znalezionych sekwencji

Entrez.efetch(...): Wysyła żądanie o pełne dane rekordów o podanych identyfikatorach.

rettype="fasta": Określa format zwracanych danych. Format FASTA zawiera nagłówek zaczynający się od znaku > oraz ciąg nukleotydów.

retmode="text": Instruuje serwer, aby przesłał dane jako czysty tekst, a nie obiekt XML.

fasta_data = handle.read(): Odczytuje całą zawartość przesłaną przez serwer i zapisuje ją w zmiennej jako jeden długi ciąg znaków

filename = f"sekwencje_{top_gene_symbol}_{tax_id}.fasta": Generuje dynamiczną nazwę pliku, wykorzystując symbol genu i TaxID

with open(filename, "w") as f:: Otwiera (lub tworzy) plik w trybie zapisu tekstowego ("w").

f.write(fasta_data): Przenosi pobrane dane z pamięci RAM komputera na dysk twardy do pliku .fasta

```
# --- 7. DOPASOWANIE MAFFT  ---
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
```

        
 if fasta_ids and os.path.exists(filename):: Zabezpieczenie sprawdzające dwa warunki: czy lista identyfikatorów nie jest pusta oraz czy fizyczny plik .fasta został poprawnie utworzony na dysku w poprzednim kroku.
 
subprocess.run([...]): Ta funkcja wstrzymuje działanie skryptu Python i uruchamia zewnętrzny program systemowy.

r"C:\Users\...\mafft.bat": Ścieżka bezwzględna do pliku wykonywalnego MAFFT. Przedrostek r (raw string) ignoruje znaki ucieczki (np. \n), traktując backslasze jako zwykłe znaki ścieżki Windows.

"--auto": Flaga przekazywana do MAFFT. Instruuje program, aby automatycznie dobrał algorytm dopasowania (np. FFT-NS-1, FFT-NS-2 lub L-INS-i) w zależności od wielkości i podobieństwa sekwencji.

capture_output=True: Powoduje, że wynik działania programu (standardowe wyjście) nie jest wypisywany bezpośrednio w konsoli, lecz zostaje przechwycony do pamięci RAM obiektu result.

text=True: Dekoduje dane binarne z procesu zewnętrznego na tekst (string), co umożliwia ich dalszą obróbkę w Pythonie.

check=True: Wymusza zgłoszenie błędu (CalledProcessError), jeśli MAFFT zakończy pracę z kodem błędu (np. z powodu uszkodzonego pliku wejściowego).

Po zakończeniu pracy przez MAFFT, dopasowane sekwencje (zawierające przerwy oznaczane minusem -) znajdują się w result.stdout.

StringIO(result.stdout): Ponieważ AlignIO oczekuje obiektu plikowego, a wynik z subprocess jest zwykłym tekstem, StringIO tworzy "wirtualny plik" w pamięci RAM.

AlignIO.read(..., "fasta"): Funkcja z biblioteki Biopython parsuje (analizuje) wynik z MAFFT. Tworzy obiekt MultipleSeqAlignment, który reprezentuje macierz, gdzie każdy wiersz to sekwencja jednego organizmu, a kolumny reprezentują odpowiadające sobie pozycje nukleotydów.

alignment.get_alignment_length(): Oblicza całkowitą długość dopasowania. W formacie MSA wszystkie sekwencje są wydłużane do tej samej długości poprzez wstawienie luk (gaps). 

Długość ta obejmuje zarówno nukleotydy, jak i wszystkie wprowadzone znaki -.

```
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
```	      
consensus_list = []: Tworzy pustą listę, w której będą przechowywane wybrane znaki (nukleotydy lub luki) dla każdej pozycji.

threshold = 0.5: Ustala próg decyzyjny na poziomie 50%. Oznacza to, że dany znak zostanie uznany za "konsensusowy", jeśli występuje w co najmniej połowie sekwencji na danej pozycji.

for i in range(alignment_len):: Pętla przechodzi przez każdą kolumnę macierzy dopasowania (od 0 do całkowitej długości dopasowania).

column = alignment[:, i]: Wykorzystuje mechanizm "slicingu" (wycinania), aby pobrać wszystkie znaki znajdujące się na pozycji i ze wszystkich sekwencji jednocześnie. Wynikiem jest ciąg znaków reprezentujący dany pionowy fragment dopasowania.

counts = Counter(column): Zlicza wystąpienia każdego znaku (A, T, C, G oraz znaku przerwy -) w aktualnej kolumnie.

most_common_char, count = counts.most_common(1)[0]: Wyciąga znak, który pojawia się najczęściej, oraz liczbę jego wystąpień. Metoda most_common(1) zwraca listę jednoelementową z krotką, dlatego na końcu znajduje się indeks [0].

if count / len(column) >= threshold:: Oblicza częstotliwość występowania najczęstszego znaku. Jeśli jest ona równa lub wyższa niż 0.5 (50%), znak ten trafia do consensus_list.
else: consensus_list.append('N'): Jeśli żadna zasada nie dominuje w stopniu wystarczającym (brak wyraźnej większości), program wstawia literę 'N' (oznaczającą nieokreślony nukleotyd/dowolny nukleotyd).

consensus_str = "".join(consensus_list): Łączy wszystkie znaki z listy w jeden ciąg tekstowy (string).

SeqRecord(...): Pakuje gotową sekwencję w obiekt klasy SeqRecord, co pozwala na dodanie metadanych technicznych:

Seq(consensus_str): Konwertuje zwykły tekst na obiekt sekwencji biologicznej.

id: Nadaje unikalny identyfikator (np. "Consensus_COI").

description: Dodaje opis zawierający informację o liczbie sekwencji źródłowych i użytym progu procentowym.

```  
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
```
AlignIO.write(alignment, "alignment_results.fasta", "fasta"): Funkcja ta bierze obiekt dopasowania wielokrotnego (macierz z lukami -) i zapisuje go w formacie FASTA. W tym pliku wszystkie sekwencje mają tę samą długość, co pozwala na ich bezpośrednie porównywanie w przeglądarkach bioinformatycznych.

consensus_filename = "consensus.fasta": Definiuje nazwę pliku dla pojedynczej, wyliczonej sekwencji wzorcowej.

SeqIO.write(consensus_record, out_handle, "fasta"): Zapisuje obiekt consensus_record (utworzony w poprzednim kroku) do pliku. W odróżnieniu od AlignIO, SeqIO służy do operowania na pojedynczych rekordach sekwencji.

Cały proces uruchamiania zewnętrznego programu i operacji na plikach jest zamknięty w bloku try...except, co zapobiega nagłemu zamknięciu programu w przypadku wystąpienia problemów:

except FileNotFoundError:: Ten blok wykonuje się tylko wtedy, gdy system nie może odnaleźć pliku mafft.bat pod wskazaną ścieżką. Najczęstszą przyczyną jest błąd w ścieżce dostępu (literówka lub inna nazwa użytkownika).

except subprocess.CalledProcessError as e:: Ten błąd występuje, gdy program MAFFT został uruchomiony, ale przerwał pracę z powodu błędu wewnętrznego (np. otrzymał uszkodzone dane wejściowe).

e.stderr: Program wypisuje wtedy konkretny komunikat błędu zwrócony bezpośrednio przez silnik MAFFT.

except Exception as e:: Jest to "siatka bezpieczeństwa" – przechwytuje wszystkie inne, nieprzewidziane błędy (np. brak miejsca na dysku, brak uprawnień do zapisu pliku), zapobiegając "wykrzaczeniu się" aplikacji i wyświetlając treść błędu.

```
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
```
if 'consensus_record' in locals():: Program sprawdza, czy zmienna consensus_record została poprawnie utworzona we wcześniejszych etapach.

NCBIWWW.qblast("blastn", "nt", ...): Funkcja wysyła żądanie do serwerów NCBI.

blastn: Określa program (porównywanie nukleotydów z nukleotydami).

nt: Wybiera bazę danych "Non-redundant nucleotide collection", czyli największy zbiór sekwencji DNA/RNA.

hitlist_size=10: Ogranicza odpowiedź serwera do 10 najbardziej dopasowanych wyników.

result_handle: Obiekt przechowujący połączenie z serwerem.

result_handle.read(): Pobiera całą odpowiedź z serwera w formacie XML (strukturę danych opisującą dopasowania).

Zapis do pliku: Kod zapisuje surowy XML na dysku (blast_results.xml). Jest to praktyka stosowana, ponieważ obiekt result_handle jest strumieniem jednorazowym – po jednym odczycie dane znikają z pamięci, a zapis na dysku pozwala na ich wielokrotne analizowanie.

NCBIXML.parse(result_file): Specjalistyczny parser, który przekształca tekstowy plik XML na hierarchiczną strukturę obiektów Pythona.

Program przetwarza wyniki, schodząc przez trzy poziomy struktury danych:

1. blast_record: Reprezentuje wynik dla jednej wysłanej sekwencji zapytania.
2. 
3. alignment: Reprezentuje konkretną sekwencję z bazy danych (np. "Genom Homo sapiens"), która pasuje do zapytania.
4. 
5. hsp (High-scoring Segment Pair): Reprezentuje konkretny fragment (podregion), w którym nastąpiło dopasowanie. Jeden organizm może mieć kilka takich fragmentów.
6. 
Wewnątrz pętli program wylicza i formatuje kluczowe wskaźniki:

* Procent identyczności: Obliczany jako stosunek liczby identycznych nukleotydów do całkowitej długości dopasowania:
  **identity = hsp.identities/hsp.align_length * 100**
* E-value (hsp.expect): Parametr statystyczny opisujący liczbę dopasowań o podobnej punktacji, które można znaleźć w bazie danych przez czysty przypadek. Im niższa wartość (bliższa zeru), tym bardziej znaczące biologicznie jest dopasowanie.
* Formatowanie tekstu:
   * [:70]: Skraca tytuł do 70 znaków.
   * {:<10.2e}: Formatuje E-value w notacji naukowej.
   * {:<10.2f}: Formatuje procenty do dwóch miejsc po przecinku.
