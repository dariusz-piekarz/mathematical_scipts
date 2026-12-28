# DG-01 — audyt naprawczy, sekcje 1–3 (28.12.2026)

Zakres: wprowadzenie oraz sekcje „Rozmaitości topologiczne”, „Atlasy i rozmaitości gładkie”, „Rozmaitości z brzegiem”. Właściciel: kontynuacja podstawowego DG. Baza odczytu `948d4ebb2f2b6af65d8c706145b69365850c0c93`; baza zapisu `01e1f91711e544bcc3ebfc2e9c16e234215c0a36`. Istotne wejścia i ścieżki zapisu porównano po równoległych commitach — bez zmian. Źródło nieaktywne: `41b7f179e00a48206c2622bd215da92a8df49333` → `7c1376ef94e20c1c72e40a61c6f0f7dac1c074a0`. Nie nadano E3, DG-01 ani DK-01. Nie powtarzano odbioru strukturalnego jako odrębnego audytu.

## Pokrycie naprawcze

### Sekcja 1, wiersze 29–277

- w. 34: definicja
- w. 42: definicja
- w. 67: uwaga: Niezmienniczość wymiaru
- w. 89: definicja: Nasycenie zbioru
- w. 119: definicja: Topologia ilorazowa
- w. 175: przyklad: Prosta z podwojonym początkiem
- w. 227: uwaga
- w. 241: fakt

1 środowisk proof; 0 TikZ. Odczyt również tekstu ciągłego, obliczeń i podpisów.

### Sekcja 2, wiersze 278–701

- w. 287: definicja
- w. 300: uwaga
- w. 345: definicja
- w. 443: definicja
- w. 459: definicja
- w. 469: lemat
- w. 488: stwierdzenie
- w. 516: definicja
- w. 522: twierdzenie
- w. 596: definicja: Struktura różniczkowa
- w. 606: definicja: Rozmaitość gładka
- w. 620: przyklad: Różne struktury na tej samej przestrzeni
- w. 643: uwaga: Intuicja: mapa, atlas i rozmaitość

3 środowisk proof; 2 TikZ. Odczyt również tekstu ciągłego, obliczeń i podpisów.

### Sekcja 3, wiersze 702–900

- w. 711: definicja: Rozmaitość gładka z brzegiem
- w. 766: stwierdzenie: Niezależność brzegu od mapy
- w. 829: przyklad: Kula, okrąg i brzeg otaczającej przestrzeni

1 środowisk proof; 0 TikZ. Odczyt również tekstu ciągłego, obliczeń i podpisów.

Łącznie 24 jednostki, 5 dowodów, 3 jawne przykłady, 2 rysunki w odczytanym zakresie. Nie dodano nowych środowisk ani przykładów. Odczyt obejmuje też wprowadzenie.

## Naprawy

- Wymiar i model zerowymiarowy.
- Konwencja wymiaru.
- Wymiar niepustej rozmaitości.
- Zastosowanie niezmienniczości wymiaru.
- Dziedzina i obliczenie nasycenia.
- Minimalność nasycenia.
- Aksjomaty i najsilniejsza topologia.
- Topologia wejściowa kontrprzykładu.
- Jawne oznaczenie klasy.
- Otwartość dwóch pełnych map.
- Baza otwartych podprzestrzeni.
- Dowód metryzowalności i parazwartości.
- Lokalna skończoność.
- Gładkie przejścia przed definicją.
- Kontekst zgodności map.
- Oznaczenia przed ilustracją.
- Zwrotność i symetria.
- Zapowiedź inkluzji.
- Druga inkluzja atlasu maksymalnego.
- Rachunek i zgodność przykładów struktur gładkich.
- Zgodność w intuicji atlasu.
- Terminologia części wspólnej.
- Dziedzina przejścia.
- Podsumowanie atlasu.
- Sfera: zbiór i odesłanie.
- Kula dowolnego wymiaru.
- Atlas z brzegiem: typy, pokrycie, zgodność i maksymalność.
- Istnienie i jednoznaczność maksymalnego atlasu przy brzegu.
- Hipotezy niezależności brzegu.
- Topologia i pokrycie brzegu.
- Zapowiedź przestrzeni stycznej.
- Typ zerowej przestrzeni.
- Kula: jawny lokalny dyfeomorfizm i jego wyznacznik.
- Okrąg: rozróżnienie dwóch rodzajów brzegu.
- Geometria naroża i poprawny obiekt.
- Liczba gramatyczna przejścia.
- Kwantyfikator w definicji brzegu.
- Oznaczenie ostatniej współrzędnej.
- Jawne mapy w dowodzie niezależności brzegu.
- Topologiczny brzeg okręgu: dowód.
- Lokalny model z iloczynu map.

Szczególne defekty: wcześniej zbyt skrótowa regularność do Urysohna; brak jawnego pokrycia i typu map w definicji atlasu półprzestrzennego; niepełna konstrukcja lokalnych współrzędnych kuli; naroże należy do produktu kul przy przecięciu ścian, nie do samego przecięcia. W dowodzie kuli sprawdzono znak rozwinięcia wyznacznika: 78 kombinacji wymiaru i usuniętego wiersza (n=1–12), wszystkie zgodne; kontrola nie zastępuje dowodu. W przykładzie dwóch struktur wyprowadzono iloraz różnicowy. W przykładzie prostej z podwojonym początkiem rozliczono otwartość, bazę i brak Hausdorffa.

## Zależności

- `GT-04::def:topog-przestrzen-ilorazowa` — `chapters/pl/general_topology/04-konstrukcje-przestrzeni-topologicznych.tex`, blob `e162fba49d7936671995f4e2fd29056fbc1a926d` (etykieta i źródłowo właściwy wynik).
- `GT-04::thm:topog-iloraz-uniwersalnosc` — `chapters/pl/general_topology/04-konstrukcje-przestrzeni-topologicznych.tex`, blob `e162fba49d7936671995f4e2fd29056fbc1a926d` (etykieta i źródłowo właściwy wynik).
- `GT-05::prop:topog-regularnosc-zwezanie` — `chapters/pl/general_topology/05-aksjomaty-oddzielania.tex`, blob `bc3ba7305313760b748ffdee78bf08c1ce6b0532` (etykieta i źródłowo właściwy wynik).
- `GT-10::thm:topog-urysohn-metryzowalnosc` — `chapters/pl/general_topology/10-metryzowalnosc.tex`, blob `72777a31b545c17a1307afd6edaf63b4c7b4f283` (etykieta i źródłowo właściwy wynik).
- `GT-15::thm:topog-parazwartosc-stone` — `chapters/pl/general_topology/15-parazwartosc-i-podzialy-jednosci.tex`, blob `3a015f3893b7985b7d4fd8e1a8f83a84a692317e` (etykieta i źródłowo właściwy wynik).
- `AM2-21::ma2:thm:inverse-function` — `chapters/pl/mathematical_analysis_ii/21-twierdzenie-o-funkcji-odwrotnej.tex`, blob `38c7b24dd3b7413e9695e5b2d7e5f8d6095b93e4` (etykieta i źródłowo właściwy wynik).

Sześć dodanych kwalifikowanych wystąpień ma zweryfikowane źródłowo cele. Prefiksy GT i AM2 są zgodne z mapowaniem identyfikatorów w backendzie. Nie uruchomiono produkcyjnego resolvera. Twierdzenie Brouwera pozostaje jawnie przytoczonym wynikiem zewnętrznym z istniejącego źródła.

## Kontrola strukturalna po zmianie

- 59/59 historycznych etykiet rozdziału, 0 duplikatów, środowiska zbilansowane.
- 13/13 TikZ identycznych w całym rozdziale, 37 środowisk proof, 15 przykładów zachowanych; zakres sekcji 4–11 identyczny tekstowo z wejściem.
- Obowiązujące otwarte odsyłacze do TD-04 i TD-06 oraz centralny odbiór aliasów nie zostały zmienione.
- Bez CI/PDF, formalnego awansu i aktywacji; nie zmieniono źródeł produkcyjnych ani DG4/TD4.

**Następnie:** audyt naprawczy sekcji 4–6 (rozmaitości zespolone, gładkie odwzorowania i przykłady rozmaitości), na bieżącym blobie. Potem sekcje 7–11, wspólny E3/DG-01, osobno wspólny S3/R3 i odbiór techniczny.
