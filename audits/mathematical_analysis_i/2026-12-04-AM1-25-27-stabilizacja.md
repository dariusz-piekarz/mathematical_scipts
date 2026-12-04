# AM1-25–27 — stabilizacja, 2026-12-04

| Rozdział | Aktualny blob | Dowody | Przykłady | Stan |
|---|---|---:|---:|---|
| AM1-25 | 948097daa7469c255d3204eaa870645d44a42b8b | 12 | 3 | 1/2 po korekcie |
| AM1-26 | 2e4567508faa19b732d8f3a6701154ce05c5d168 | 5 | 5 | 2/2 + kontrola sceptyczna |
| AM1-27 | 4d03604160de806f59754ac5e0f1eec8efce89b8 | 4 | 4 | 2/2 + kontrola sceptyczna |

AM1-25: ponowny pełny odczyt. Weryfikacja konwencji zera ujawniła niedokładny odsyłacz: definicja ma1:def:real-power-supremum dotyczy dodatnich podstaw, konwencja zera jest w AM1-07 przed twierdzeniem ma1:thm:real-power-boundary-limits. Poprawiono odsyłacz (01eac1a865bef76de7d803f3534878f4d63df350); porównanie pełnych źródeł przed i po zmianie potwierdziło wyłączność tej korekty. Po zapisie pełny czysty odczyt 1/2. Sprawdzono skończoność kresów siecznych, znaki przy mnożeniu nierówności, przypadki r=0,1 i x=-1, równość Jensena z wagami zerowymi i Younga z zerowymi argumentami, przykłady przegięć. Drugi czysty odczyt i końcowa kontrola sceptyczna pozostają otwarte.

AM1-26: drugi pełny odczyt niezmienionego źródła i celowa kontrola sceptyczna. Przy zerach funkcji porównawczej reguły O/o stosowane są bez dzielenia; w relacji równoważności mianowniki są ostatecznie niezerowe. Suma równoważników wymaga warunku zgodności znaków, kontrprzykład daje iloraz 3. W obcięciu szeregu silniowego (j+1)x<=sqrt(x)<1/2 dla j+1<=m(x), więc ogon jest ograniczony przez 2(N+1)!x^(N+1). Jednoznaczność współczynników i rachunek reszt przy x<0 poprawne. Granice wzrostu potwierdzone w AM1-18.

AM1-27: drugi pełny odczyt i celowa kontrola sceptyczna. Darboux: znaki ilorazów na końcach wykluczają minimum na końcach; przeciwny porządek pochodnych przez -f. W 0/0 niezerowość g' zapewnia iniektywność g i możliwość wykluczenia ewentualnego zera; przy przejściu y do a x jest ustalone. Przy nieskończonym mianowniku czynnik 1-g(b)/g(x)>1/2 niezależnie od znaku g, a granica licznika nie jest wymagana. Oszacowania dla L skończonego i obu nieskończoności prawidłowe; kolejne zastosowania reguły wymagają osobnej kontroli założeń. Odsyłacze do AM1-21 potwierdzone.

Kontrola przykładów: 12/12 jawnych, dodatkowo obliczenia i kontrprzykłady w tekście; bez rozbudowy. Rysunki kontrolowane źródłowo, nie w PDF. Kontrola sceptyczna jest wykonana przez tego samego audytora, nie zastępuje niezależnego odbioru. CI/PDF i formalne DG-01/E3 otwarte. AM2 bez zmian.
