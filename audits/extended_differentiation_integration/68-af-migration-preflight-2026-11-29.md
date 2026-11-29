# RTPC — przygotowanie wycofania powtórzeń AF

Baza 6819fe13f98fc65a75090e71c1c227cd06b43861. Run 46296059673: static, migration-map i registration-payload PASS; kompilacje w toku w chwili kontroli. Artefakt 15324276901 odczytano w całości (source 3a7870f649eabfe0a24d7526111a035f1ac33bbc). Cztery migrowane pliki AF-14, AF-15, AF-15A, AF-15B: 197 etykiet, 61 z dodatkowymi właścicielami. Porównano z bieżącym drzewem integracyjnym 3abe0e2ce49090907a96da83692ed15244ecd383: wszystkie cztery bloby identyczne z manifestem.

## Odsyłacze poza migrowanymi rozdziałami

38 kwalifikowanych, 7 zwykłych w aktywnym AF, 30 w kandydacie FSG. Kwalifikowane: AM2 18, ME 15, DG 2, PDE 2, OP 1. Dla aktywnego AF dokładne cele numeryczne:

| Plik | Etykieta | Liczba | Cel |
|---|---|---:|---|
| AF-16 | thm:chain14 | 1 | RTPC-17 |
| AF-16 | ex:positive-hessian15 | 1 | RTPC-18 |
| AF-30 | lem:neumann15 | 2 | RTPC-18 |
| AF-31 | lem:neumann15 | 3 | RTPC-18 |

Nie wybierać globalnie po etykiecie. Sprawdzono rzeczywiste definicje lematu Neumanna w AF-15 oraz AM2-07: pierwsza dotyczy operatorów na rzeczywistej lub zespolonej przestrzeni Banacha, druga ogólnej algebry Banacha z jedynką normy 1. W AF zachować dotychczasowe znaczenie poprzez selektywny import z RTPC-18 i odrębne przypisania właściciela dla AF-30/31. AM2-07 nie modyfikować na podstawie kolizji etykiety. Przy indeksowaniu aplikacji sprawdzić kuratorowane aliasy dla zwykłych odsyłaczy; kwalifikowane przepiąć na konkretne RTPC-NN. RTPC nadal korzysta z AF-07, AF-12 i AF-16 (importy istniejące w masterze), dlatego po migracji AF potrzebna jest dwukierunkowa kompilacja aux i zachowanie historycznej numeracji sekcji AF.

## FSG

29 z 30 wystąpień ma dokładnie jednego właściciela wewnątrz kandydata FSG. 14 w pierwszych dwóch rozdziałach odnosi się do wyników tych rozdziałów, 15 w FSG-03/04 odnosi się do wyników FSG-01/02. Dla tych 29 nie przepinać odsyłaczy na tym etapie; ustalenie lokalnej własności nie jest audytem matematycznej równoważności. Jedyny wyjątek: FSG-01, sec:integral-vector15b, brak właściciela w FSG — przyszły odsyłacz do RTPC-22 (sprawdzić kontekst i właściciela podczas migracji). Ostateczna eliminacja powtórzeń FSG-01/02 wymaga odrębnego uzgodnienia z RTPC-17/18.

Nie zmieniono aktywnych źródeł. Próbna migracja AM2 nie ma jeszcze potwierdzenia końcowego CI. Po nim wykonać próbne wycofanie AF-14/15/15A/15B z mastera, katalogu i drzewa; zachować AF-16 oraz pozostałe rozdziały i ich historyczne numery. Kontrola 197 etykiet, 38 kwalifikowanych i 7 numerycznych odsyłaczy, kompilacja AF i RTPC. Następnie uzgodnienie TM-30.
