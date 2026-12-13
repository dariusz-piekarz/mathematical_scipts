# AZ1-03 — pełny odczyt naprawczy R3/S3 (partia 2)

Gałąź az1-integration-2026-12-08. Źródło drafts/pl/complex_analysis_i/03-zespolone-funkcje-elementarne.tex: a031948431636bf2c2a176f74757a77a2b85853b → bb1caa9d9db43cb71d977f5132ab1a0f0c49c9c4, commit b40f48409fb8127cde3ce5d4031c83a691ef7404. Wejście 3a620107b8177033f8f456ef36a9c408cdbf7e87. Archiwum 521e6759d66da03ec403c7adf3875abc88ba1a58 oraz historyczny raport odczytane. AGENTS.md na wejściu: R3/S3 osobno. Odczyt ręczny i porównanie formalnych środowisk z archiwum, bez wykonawczego CLI pilotażu.

## Odczyt jednostek

Numeracja 1–41 jak w raporcie migration-repair-01. P = brak nowego defektu w odczycie kompletności wejścia (PASS w tej lokalnej kontroli, nie formalny odbiór); D = defekt wejścia, poprawiony, otwarty do czystego odczytu. Ocena R3 dotyczy hipotez, dobrego określenia i sensowności; S3 typów, kwantyfikatorów i zakresu. Nie zastępuje niezależnego audytu poprawności wszystkich dowodów.

| Nr | Jednostka / sprawdzony zakres | R3 | S3 |
|---:|---|---|---|
| 1 | exp: obraz, włókna, dziedzina | P | P |
| 2 | exp: promień, różniczkowanie, postać biegunowa, okresowość | P | P |
| 3 | trig: cztery funkcje całkowite, niezerowe mianowniki | P | P |
| 4 | szeregi, pochodne, wzory dodawania dla z,w w C | P | P |
| 5 | bezwzględna zbieżność, niezerowość A,B, parzystość | P | P |
| 6 | zera, otwarte dziedziny ilorazów | P | P |
| 7 | równoważności wykładnicze i zastosowanie ilorazu | P | P |
| 8 | x,y rzeczywiste; nieograniczoność sin i cos | P | P |
| 9 | gałąź log: ciągłość, U otwarty bez zera | P | P |
| 10 | log główny: jawny warunek punktowy oraz typ L | P | D |
| 11 | r+x>0; arctan, ciągłość, jednoznaczność | P | P |
| 12 | dowolna gałąź na U, pochodna w każdym punkcie | P | P |
| 13 | z+h w U, eta różna od zera, granica | P | P |
| 14 | niepusty spójny U; przesunięte cięcie, brak globalnej gałęzi | P | P |
| 15 | dyskretność, spójność, końce przedziału | P | P |
| 16 | z,w,zw w D; warunek prawa dodawania | P | P |
| 17 | pas S_theta, y rzeczywiste w granicach jednostronnych | P | D |
| 18 | iniektywność, surjektywność, granice i brak przedłużenia | P | P |
| 19 | rysunek pasa i cięcia, opis ograniczonych fragmentów | P | P |
| 20 | zbiór wartości potęgi: istnienie i niezależność od w | D | P |
| 21 | przesunięcie gałęzi: dobre określenie i jawna tożsamość funkcji | D | D |
| 22 | osobny kontekst dowolnego z poza U; jawny dowód odwrotnej implikacji | D | D |
| 23 | n całkowite dodatnie; z w D, przypadek 0, potęga o wykładniku i | P | P |
| 24 | przykład z oraz z² w D, wybór wartości głównych | P | P |
| 25 | p,q całkowite, q dodatnie, względna pierwszość | P | D |
| 26 | klasy modulo q, przypadek niewymierny/nierealny | P | P |
| 27 | brak globalnego pierwiastka; kwantyfikator po wszystkich z | P | D |
| 28 | skończony zbiór pierwiastków jedności i spójność | P | P |
| 29 | wszystkie rozwiązania; znaczenie znaków i przypadek v=0 | P | D |
| 30 | cztery równania kwadratowe, niezerowy wyraz wolny | P | P |
| 31 | naturalne dziedziny ilorazów, wykluczone wartości | P | P |
| 32 | u różne od 0,-1; bijekcje dziedzin cot i coth | P | P |
| 33 | lokalne gałęzie na B, typy i pochodne | P | P |
| 34 | a,b rzeczywiste, jawne przejście od różnicy log do wykładniczej | P | D |
| 35 | punkty krytyczne i sprzeczność z regułą łańcuchową | P | P |
| 36 | otwartość E,F, znaczenie iE i położenie półprostych | P | D |
| 37 | x,y,a,b rzeczywiste; wybór właściwego pierwiastka | P | D |
| 38 | rysunki E,F, końce cięć i podpisy | P | P |
| 39 | arcosh na G, dziedzina i pochodna | P | P |
| 40 | q niezerowe, u poza cięciem, rzeczywiste z>1 | P | P |
| 41 | przypisanie A,V do E i H,T do F, rzeczywiste ograniczenia i arcoth | P | D |

Tekst ciągły: wstęp (exp, log, argument) P/P; przypomnienie exp P/P; rozwiązania równania log — R3 P, S3 D (jawne z,w); D i jego zakres P/P; definicja gałęzi odwrotnej P/P; Q — R3 D (jawne uzasadnienie Q²=v, holomorficzności i dodatniej części rzeczywistej), S3 P. Rysunki oceniono na poziomie źródła, nie aktualnego PDF. 17 lokalnych zamian, 12 formalnych środowisk zmienionych względem wejścia, pozostałe zmiany w kontekście. Brak nowej błędnej tezy lub błędnego wyniku rachunku w przejrzanym zakresie; nie przeprowadzono od podstaw ponownego audytu historycznych rachunków.

## Pokrycie historyczne i zależności

Odczytano historyczny raport 2/2 (w tym odwróconą kolejność sprawdzenia dowodów, trzy przykłady, oba rysunki; dawne CI i PDF PASS na archiwalnym blobie). Z 41 środowisk 11 jest identycznych bajtowo z archiwum: 4,6,8,15,16,19,24,26,32,35,38; 30 pozostałych różni się. Spośród 15 dowodów tylko 15,26,32 są bajtowo identyczne; pozostałe 12 różnią się co najmniej redakcją lub odsyłaczem. Przykłady 8,16 identyczne, 23 zmieniony w poprzedniej partii (jawność dziedziny i kwalifikowany odsyłacz). Rysunki 19,38 identyczne. Nie zmieniano ich kodu ani wyników obliczeń. Zachować udokumentowane historyczne rachunki; nie uznawać zmiany samego odsyłacza za równoważność zależności. Rozliczenie dowodów zmienionych tylko technicznie i ich rzeczywistych zależności wymaga jeszcze porównania AM1-19, AM2-11, AZ1-02 z aktualnymi wejściami. Aktualność historycznych odbiorów w nowym kontekście nie została formalnie zatwierdzona. Nie nadawano 2+1 ani 1+1.

Statyka wykonana w skrypcie porównawczym: 41 środowisk, 15 dowodów, 21/21 etykiet zachowanych, 20/20 lokalnych wystąpień ma cel (dwa nowe odsyłacze do istniejących etykiet), 29 kwalifikowanych wystąpień bez zmiany względem poprzedniej partii, stos środowisk zbilansowany. Nie uruchomiono pełnego resolvera ani ponownej walidacji źródeł zewnętrznych. Bez CI, PDF, integracji do aktywnego katalogu, formalnego DK-01/E3/DG-01 oraz zmian ITER6.

Następnie: uzgodnić aktualne bloby trzech zależności i semantyczną równoważność odsyłaczy, rozliczyć 12 zmienionych dowodów jednostkowo, wykonać pierwszy czysty odczyt zmienionego zakresu (z kontekstem i zależnościami) oraz uzupełnić brakujące pokrycie historyczne. Nie powtarzać poprawnych odebranych rachunków bez przyczyny. Przydział nadal wyłącznie AZ1-03.
