# P2 — pakiet wejściowy dla właściciela LIE-08 (08.12.2026)

Propozycja pilotażu w ramach już zaplanowanego przeglądu LIE-08, nie nowy przydział ani odbiór. Odczyt 4991fade41466c31bfbfa5bb5db877ddc1f57179, ścieżka chapters/pl/lie_algebras/08-sprzezonosc-i-klasyfikacja-algebr-liego.tex, blob f8e7a6e211761b3bf4f29239c51371116e5b994f. Plan docs/pl/PLAN_ALGEBR_LIEGO.md, blob 2353e1c8c1480b8d92a9872c01fadc8d8943edb1. Przed użyciem odczytać bieżący HEAD i plan, potwierdzić przydział właścicielski. Centralny czat nie modyfikuje źródła.

## Inwentarz kandydatów

| Rodzaj | Zakres wierszy | Etykieta lub kandydat na właściciela |
|---|---|---|
| Definicja | 9–13 | aa:def:lie-zariski-principal |
| Lemat i dowód | 17–23; 24–41 | aa:lem:lie-dominant-image |
| Przykład | 43–46 | aa:prz:lie-dominant-image |
| Definicja | 50–53 | aa:def:lie-toral-regular |
| Lemat i dowód | 55–64; 65–67 | aa:lem:lie-regular-centralizer |
| Definicja | 69–72 | aa:def:lie-elementary-inner |
| Twierdzenie i dowód | 78–81; 82–108 | aa:tw:lie-conjugate-toral |
| Rysunek | 111–120 | kandydat, sprawdzić podpis i otoczenie |
| Wniosek i dowód | 125–128; 129–131 | aa:cor:lie-rank-invariant |
| Przykład | 133–142 | aa:prz:lie-regular-sl2 |
| Twierdzenie i dowód | 146–154; 155–161 | aa:tw:lie-semisimple-classification |
| Przykład | 163–166 | aa:prz:lie-bc-classification |
| Uwaga | 168–170 | zakres twierdzenia o podalgebrach Cartana |

Funkcja scan z wersji lexical-0.2: 5 dowodów, 3 przykłady, 3 definicje, 2 lematy, 2 twierdzenia, 1 wniosek, 1 uwaga, 1 rysunek, 2 środowiska strukturalne. Zero diagnostyk i pełna rekonstrukcja tekstu. Wiersze są pomocnicze, nie trwałe identyfikatory. Przypisanie dowodu do wyniku wymaga potwierdzenia.

Poza środowiskami: wprowadzenie (1–9, zawiera historyczny odsyłacz AA-62), argument o D(pq) (13–17), argument o nilpotentności ad_x i automorfizmach (72–78), nagłówki sekcji (46–50, 142–146). Uwzględnić rozłączną mapę bajtową, także otoczenie rysunku i białe znaki. Nie zakładać, że argument w uwadze jest wyłącznie kontekstem. Zgłoszenie historycznych odwołań do AA-62 i AA-59 do weryfikacji właściciela, nie automatyczna naprawa.

## Przebieg P2

1. Właściciel odczytuje właściwe raporty historyczne i ustala, które jednostki mają ważne dowody. Nie tworzy retrospektywnych fikcyjnych odczytów.
2. Przed potrzebną poprawką zapisuje mapę semantyczną i zależności lokalne oraz zewnętrzne; porównuje z aktualnym ekstraktem, zatwierdza zakres niejawny i cele odsyłaczy.
3. Po rzeczywiście potrzebnych zmianach porównuje wersje, odróżnia wpływ matematyczny od technicznego; ponawia wyłącznie wymagane 2+1 / 1+1. Zachowuje oryginalne raporty. Gdy brak wcześniejszej mapy, korzysta z istniejącej procedury uzgodnienia historycznego.
4. Sprawdza bramkę pokrycia i (jeśli dane wejściowe spełniają kontrakt) zachowywanie dowodów. Formalny odbiór nadal wymaga właściwego CI/PDF i rejestrów.
5. Zapisuje punkt wznowienia oraz uwagi o koszcie narzędzi. Centralny czat ocenia ich przydatność, a nie przejmuje matematycznego odbioru.

P1: końcowy CI na ITER6 48096770239 PASS, odrębna próba pełnego resolvera LIE-07 i punktu wznowienia: gałąź audit-pilot-p1-lie07-2026-12-08, commit d9c9fea3d2faf1aae3bf657b58a450fb89ff2f43, run 48097497058 (w toku w chwili zapisu). P2 otwarty do rzeczywistej pracy właściciela. Nie zmieniano źródeł, statusów ani planów lokalnych.
