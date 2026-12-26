# AZ1-29 — pierwsza stabilizacja, partia 5: sekcja 4

13.12.2026. Przydział AZ I. Przypięty commit 7756963fe9df3ec56d69f56a443d93a2a2471326, źródło drafts/pl/complex_analysis_i/29-zachowanie-na-brzegu.tex, blob fc102c20998ce0b7408077fa4008fea15b5f1ce0. Odczyt wierszy 2099–2670: 7 jednostek, 5 dowodów i tekst ciągły. Porównanie z c54d590919a837e0ac8cd48845ae366c532fa415 potwierdziło zgodność zakresu po pominięciu końcowych białych znaków. AGENTS 763afaeca98643e8f8aed77158cfb218cd010b2c; zgodne bloby wcześniej odczytanych standardów i rejestrów; aktualny plan.

| Jednostka | R3 | S3 | Wynik |
|---|---|---|---|
| az1:def:caratheodory-kernel | PASS | PASS | Składowa zbioru otwartego, degeneracja, wszystkie podciągi i wspólny punkt bazowy. |
| az1:lem:kernel-compact-characterization | PASS | PASS | Skończone podpokrycie, maksimum progów, puste zbiory, odwrotna inkluzja przez dyski zwarte i spójność. |
| az1:def:kernel-normalized-maps | PASS | PASS | Normalizacja Riemanna i jednoznaczność po odwróceniu, dodatnia pochodna. |
| az1:lem:kernel-normality-omitted | PASS | PASS | Lokalna normalność i przekątna; Zalcman, wykluczenie biegunów przez Hurwitza dla odwrotności, równoważność metryk na ograniczonych wartościach, różnowartościowość i pomijanie b; klasyfikacja osobliwości w nieskończoności, Liouville; wspólna wartość wyklucza granicę nieskończoną. |
| az1:lem:kernel-limit-image | PASS | PASS | Schwarz i degeneracja; Hurwitz, otwartość obrazu, Rouché i zwarte podzbiory; wyczerpanie K, Montel na otwartych (także niespójnych) zbiorach, maksimum modułu i granica złożeń. |
| az1:thm:caratheodory-kernel-convergence | poprawiono precyzję tezy | poprawiono | Jawna kwantyfikacja istnienia właściwego K i identyfikacja K=f(D), przesunięcie definicji d_n przed rozgałęzienia dowodu; argumenty matematyczne bez zmian. Czysty odczyt tej jednostki pozostaje otwarty. |
| az1:cor:kernel-inverse-convergence | PASS | PASS | Argument przekątniowy, jednoznaczność granicy, ruchome dziedziny, oszacowanie Schwarza dla całej płaszczyzny, pusty zbiór. |

Poprawki zapisano w d1183668a2dafa013fbc476cb01406afb549e1f0, nowy blob 2be7591f85be5078dbb936622c251702f23345be. Porównanie źródeł potwierdziło bajtową identyczność całego tekstu przed twierdzeniem i od następującego po nim wniosku (włącznie); zmiana ograniczona do wierszy 2500–2615. Wniosek nie zmienia zastosowania twierdzenia, ponieważ hipoteza właściwego jądra i identyfikacja granicy pozostają te same. Nie resetowano pozostałych jednostek.

## Zależności i kontrola statyczna
23 wystąpienia atlasref do 16 celów w 9 źródłach AZ1-09/10/11/14/17/25/26/27/28; odczytano wszystkie 16 kontraktów, bloby zgodne z raportem naprawczym partii 5. Szczególnie potwierdzono, że Montel obejmuje niepuste zbiory otwarte, nie tylko obszary. 11 lokalnych ref do 6 celów w odczytanej wersji. Na nowym blobie 50/50 unikatowych etykiet, stos środowisk i lokalne ref/eqref bez braków. Ręczny odczyt API, bez checkoutu, produkcyjnego resolvera i CI/PDF. Kwerenda archiwalna i właściciel Jordana–Schoenfliesa otwarte.

## Punkt wznowienia
Pierwsza stabilizacja: 36/44 jednostek, 28/35 dowodów, 3/5 pełnych sekcji; sekcja 4: 6/7 jednostek, 4/5 dowodów. Następnie czysty odczyt zmienionego twierdzenia o zbieżności jąder i jego dowodu, potem sekcja 5 (7 jednostek, 6 dowodów). Druga stabilizacja i sceptyczny odbiór otwarte, formalne DK-01, E3/DG-01 i odbiór techniczny nie nadane. Bez zmian ITER6 i ponawiania AZ1-01–28.
