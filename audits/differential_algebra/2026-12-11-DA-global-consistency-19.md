# DA — globalny audyt spójności, partia 19 (11.12.2026)

DA-owner. Migawka drzewa odczytu: 52653d30bae793baf683e83e2549a0dc79930e4d (pełne drzewo, bez obcięcia). Kontynuacja partii 18, bez ponawiania E3/DG-01 i bez zmian TeX lub migracji AP.

## Skan pozostałych szkiców

Odczytano pełne teksty wszystkich 42 plików drafts/pl poza DA: AA 4, ALG 10, LIE 10, AL 8, AM1 9, AM2 1. Wszystkie zwrócone bloby zgodne z migawką. Wzorzec leksykalny obejmował Buchberger, Gröbner i warianty TeX, Rosenfeld, Raudenbusch, Picard–Vessiot, Kolchin/Kołczyn, Kovacic/Kovačič, Risch, różniczkowe domknięcie/ideały/wielomiany/ciała, DCF0 i label/ref da:. 15 trafień w dwóch plikach: 13 w ALG-20 to twierdzenie Liego–Kolchina, dwa w PLAN_UZUPELNIEN_AA.md (w. 200 i 221) to podciąg dcf0 identyfikatora SHA LST-26. Brak nowego potwierdzonego właściciela lub zależności DA. Łącznie z raportami 17–18 skan katalogów sources/pl i drafts/pl poza szkicami DA: 89+42=131/131 plików w zakresie wzorca; zachowano wcześniejsze ustalenie o zapowiedzi baz Gröbnera w monolicie ALG. Nie jest to dowód braku dowolnych niejawnych odpowiedników ani skan historii Git.

## Szkice DA

Odczytano obie strony 11 par. Wszystkie etykiety zachowane (218/218), identyczne liczby środowisk matematycznych, w tym 112 dowodów i 36 przykładów. Jedyna różnica liczby pomocniczych środowisk to aligned w DA-16. Porównanie wierszy nie jest samoistnym dowodem równoważności matematycznej.

| DA | Wiersze szkic/aktywne | Etykiety | Dowody | Przykłady | Uzgodnienie |
|---|---:|---:|---:|---:|---|
| 02 | 425/477 | 16 | 6 | 6 | konteksty, generowanie, derywacje; raport DA-01-02-context-repair-02 |
| 10 | 596/670 | 24 | 10 | 7 | konteksty porządku, redukcji i nasycenia; DA-10-context-repair-02 |
| 11 | 375/443 | 15 | 8 | 5 | generowanie radykalne i zakresy; DA-11-context-repair-02 |
| 12 | 375/465 | 18 | 8 | 5 | ewaluacja, topologia, typy; DA-12-context-repair-02 |
| 13 | 476/603 | 18 | 8 | 5 | rodziny indeksowane, separant, filtracja; DA-13-context-repair-02 |
| 14 | 553/559 | 13 | 7 | 3 | zakresy indeksów, wstęp i konteksty; DA-14-context-repair-02 |
| 15 | 757/757 | 15 | 8 | 3 | komentarz i terminologia funktora iloczynu tensorowego/rozszerzenia skalarów |
| 16 | 1123/1124 | 15 | 7 | 2 | komentarz i aligned; DA-16-layout-repair |
| 17 | 1488/1497 | 24 | 13 | 0 | komentarz, terminologia tensorowa i doprecyzowanie macierzy fundamentalnej; global-consistency-09/10 |
| 18 | 1231/1231 | 20 | 15 | 0 | tylko dwa komentarze; DA-18-activation |
| 19 | 3092/3089 | 40 | 22 | 0 | komentarz, równoważność i podsumowanie, uwzględniamy także stałe; DA-19-typographic-revalidation i terminology-revalidation |

Dla DA-15–19 odczytano wszystkie różne niepuste wiersze po normalizacji białych znaków (liczby wierszy szkic/aktywne: 4/4, 5/4, 7/16, 2/2, 11/11). DA-15: trzy zmiany terminologiczne poza komentarzem nie zmieniają dokładności funktora nad ciałem. DA-17: sformułowanie o dwóch zanurzeniach ustalających K do wspólnego F, macierz przejścia w GL_n(C_F), zgodne z raportem 10 i DA-05; pozostałe zmiany terminologiczne. DA-16/18/19 zgodne z raportami wskazanymi w tabeli. Brak stwierdzonego ubytku treści w odczytanych różnicach.

Dla DA-02/10–14 odczytano reprezentatywne różnice tekstu oraz lokalne raporty z 09.12. Raporty uzasadniają obserwowane kampanie R3/S3, lecz w DA-02/10–13 opisują ostatni etap, nie cały łańcuch od szkicu; nie zaliczono wszystkich różnic semantycznych. DA-14 raport podaje bezpośrednio blob szkicu i opis 17 zmian; pełne uzgodnienie wszystkich hunków pozostaje do wykonania razem z wcześniejszymi pięcioma parami. Wiersze różne po normalizacji szkic/aktywne: 02 59/111, 10 86/161, 11 97/165, 12 89/178, 13 110/237, 14 21/27.

## Stan

Skan leksykalny archiwów zakończony w zadanym zakresie; strukturalna kontrola szkiców DA 11/11; szczegółowe uzgodnienie różnic 5/11. Brak potwierdzonej utraty jednostki, bez deklaracji pełnego domknięcia semantycznego archiwów. Następnie pełne porównanie pozostałych sześciu par z łańcuchem lokalnych raportów, potem zależności niejawne i przechodnie, aktualny resolver, rejestry i pełna aplikacja. Bez nowych statusów audytowych lub CI. AP po DA.
