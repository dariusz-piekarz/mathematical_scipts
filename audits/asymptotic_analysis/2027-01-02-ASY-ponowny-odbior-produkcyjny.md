# ASY — ponowny odbiór produkcyjny (2 I 2027)

Źródła: ITER6 `2abc6b66e5907bd081f8984f253e4327da55758a`,
zweryfikowane drzewo `2045a34e8a56342423f72465ce50589a2a4cf65e`.
Zakres 24 rozdziałów i wprowadzenie, 186 dowodów, 58 przykładów,
284 etykiety, 259 jednostek. 393/393 odsyłaczy (271 wewnętrznych,
122 kwalifikowane, 40 zewnętrznych właścicieli), 57 ścieżek zależności.
24/24 regresje: 511214 dokładnych asercji i 2547 kontroli numerycznych.
Pełna kontrola lokalna DG-01/S3/R3/E3 w 24 raportach ponownych.
Zachowane jawne głębokie przesłanki: globalne rozwinięcia Olvera
oraz przedłużanie zanurzeń pełnego ciała transszeregów (ASY-03/24).

CI zakresu tomu: osiem zaliczonych workflow na tym commicie:
ASY 53215987825, Canonical 53215987775, notation 53215987865,
Polish 53215987815, chart 53215987795, grading 53215987828,
linear manifests 53215987806, sequential 53215987894.
Globalny workflow aplikacji 53215987776 nie jest zielony: joby
164795671518 (Windows) i 164795671549 (Linux) zakończone błędem
w pełnej aplikacyjnej regresji (odpowiednio 14/6 i 36/5 failures/errors).
W obu środowiskach 3/3 testy integracji ASY przeszły. Błędy dotyczą
m.in. nieaktualnych mapowań Lean LST/LA, testów supervisora,
rozwiązania dawnych etykiet TOP, środowiska zadanie, preambuły DA
(rozbieżny komentarz 01–19/01–27 istnieje już na f1028bb), oraz AP
na Windows. W tej zmianie nie modyfikowano tych źródeł i testów.
Pozostały job przeglądarkowy był jeszcze w toku w chwili odbioru.
Nie deklarujemy 9/9 globalnie ani naprawy aplikacji w tym audycie.

Produkcja ASY-PDF art. 18431319117, 158 stron (wcześniej 138),
SHA256 `5fe649eca516414828f62d90e24eb816b9ac4a2ec029c2c2406dbc4f8d7766a0`.
Log pdfLaTeX bez przepełnień, niezdefiniowanych odsyłaczy, zdublowanych
celów i brakujących znaków. 397 linków lokalnych, 50 URI, 126 zakładek
w tym 25 rozdziałowych, zero błędnych celów i bloków poza stroną.
Porównanie z wcześniejszym PDF: 2 strony identyczne rastrowo,
pozostałe po zmianie treści i łamaniu strony; wszystkie 158 stron
przejrzano na 14 arkuszach kontaktowych (s. 48 zawiera krótki akapit
literatury, poprawny układ, nie jest stroną pustą). Nie ma obciętych
wzorów ani znikających znaków. Zapisany plik Library porównano
z produkcją: 158/158 stron identyczne rastrowo i tekstowo, identyczne
zakładki i liczby odsyłaczy. Pełny poprawiony PDF doręczono użytkownikowi.

Odbiór ASY jest zakresowy. Usterki aplikacji pozostają odrębnym
zadaniem; nie maskujemy ich jako sukcesu całego repozytorium.
Po ASY kontynuowany jest TCN i wszystkie ANI, następnie TA.
