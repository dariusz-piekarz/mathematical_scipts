# TG-01–16 — punktowa rewalidacja delty odsyłaczy i języka

Porównanie kompletu 16 plików z `/tmp/tg-work/before` z ich odpowiednikami w `/tmp/tg-work/build/chapters/pl/galois_theory`. Nie powtarzano audytu rozdziałów bez zmian ani pełnych dowodów. Źródła nietknięte.

## Odsyłacze

24/24 wystąpienia `atlasref` zastąpiły zewnętrzne `ref`; zidentyfikowano 13 unikatowych etykiet. Niezależnie potwierdzono każdą etykietę literalnie w odpowiednim pliku AA (lokalny checkout Atlasu) i sprawdzono treść obiektu oraz kontekst użycia:

| Etykieta docelowa | Rozdział | Wystąpienia | Wynik merytoryczny |
|---|---|---:|---|
| `aa:tw:orbita-stabilizator` | AA-03 | 2 | PASS (działania przechodnie, rozmiary orbit 3) |
| `aa:ch:szeregi` | AA-05 | 2 | PASS (szeregi podnormalne i rozwiązalność) |
| `aa:tw:solvable-series` | AA-05 | 1 | PASS (równoważność szeregu z abelowymi ilorazami) |
| `aa:lem:solvable-extension` | AA-05 | 1 | PASS (rozwiązalność jądra i ilorazu) |
| `aa:tw:a5-simple` | AA-05 | 1 | PASS (nieabelowość i prostota A₅) |
| `aa:wn:a5-not-solvable` | AA-05 | 2 | PASS (nierozwiązalność A₅) |
| `aa:tw:eisenstein` | AA-11 | 5 | PASS (nierozkładalność nad ciałem ułamków UFD) |
| `aa:wn:abelian-fg-structure` | AA-17 | 1 | PASS (skończona grupa abelowa jako suma grup cyklicznych) |
| `aa:ch:fields-fractions` | AA-19 | 2 | PASS (konstrukcja liczb zespolonych jako par rzeczywistych) |
| `aa:tw:prime-subfield` | AA-19 | 1 | PASS (podciało pierwsze w dodatniej charakterystyce) |
| `aa:tw:field-frobenius` | AA-19 | 1 | PASS (automorfizm Frobeniusa ciała skończonego) |
| `aa:tw:fundamental-symmetric` | AA-20 | 3 | PASS (jednoznaczność wielomianu symetrycznego w elementarnych, również nad Z) |
| `aa:tw:vieta-general` | AA-20 | 2 | PASS (współczynniki monicznego wielomianu i elementarne symetryczne) |

## Korekty minimalne po zmianach

Treść merytoryczna wszystkich 24 odsyłaczy zachowana, lecz trzy wystąpienia wymagają kosmetycznego dopasowania tekstu otaczającego makro:

1. TG-01:381–382: po `\atlasref{AA-11::aa:tw:eisenstein}{kryterium Eisensteina}` usunąć następujące `(kryterium Eisensteina)`, pozostawić `dla $p=2$.`
2. TG-02:430–431: po `\atlasref{AA-11::aa:tw:eisenstein}{kryterium Eisensteina}` usunąć następujące `(kryterium Eisensteina)`, pozostawić `, zastosowanego do dziedziny ...`.
3. TG-01:514–516: zdanie po migracji powtarza opis wniosku i pozostawia podmiot domyślny. Zastąpić przez `Na mocy \atlasref{AA-17::aa:wn:abelian-fg-structure}{wniosku o klasyfikacji skończenie generowanych grup abelowych} grupa $G$ jest sumą prostą skończenie wielu grup cyklicznych.` Dotychczasowy opis „o klasyfikacji skończenie generowanych grup abelowych” po makrze usunąć.

## Terminologia

- 20/20 zamian „tożsamość” → „identyczność” poprawne fleksyjnie (łącznie z odmianami i wielką literą na początku tytułu lub zdania). Nie wykryto zmiany treści równości ani wzorów.
- TG-14:264: w kontekście abstrakcyjnej grupy C₂ „Obraz ten nie może być identycznością” lepiej: „Obraz ten nie może być elementem neutralnym grupy $C_2$, gdyż transpozycje generują $S_4$”. To precyzuje typ obiektu; już wejściowa wersja „tożsamością” miała ten sam mankament.
- W zakresie „niezdegenerowania” nie ma zmiany w delcie: forma śladu jest określana jako niezdegenerowana, a „niezdegenerowanie” występuje poprawnie w TG-04:274,495, TG-06:267 i TG-08:99 zarówno przed migracją, jak i po niej. Brak „niewyrodzony”.
- Powtórzenie nazwy twierdzenia w nawiasie w TG-14:102, TG-15:40 i TG-16:41 nie jest błędem fleksji; stylistycznie można objąć jednym `atlasref` nazwę w tekście głównym i usunąć nawias, lecz nie wymaga to dodatkowego odbioru matematycznego. Pozostałe odsyłacze poprawnie odmienione według zdań otaczających.

**Wynik końcowy: odbiór merytoryczny odsyłaczy PASS (24/24); językowy warunkowy do trzech drobnych korekt oraz zalecanego uściślenia elementu neutralnego.** Sprawdzić wyłącznie poprawione frazy; żadnych powtórnych pełnych audytów TG-01–16.

Wszystkie wskazane korekty powtórzeń i elementu neutralnego C₂ zostały wykonane. Zamiast zewnętrznego AUX stosujemy kwalifikowane odsyłacze Atlasu, aby TG był samodzielnie składany (24/24 cele potwierdzone).
