# AA-05–06 — zastosowanie napraw R3/S3

Właściciel AA-DK01-R3S3-2026-12-08, zakres AA-01–26 według planu. Stan wejściowy fa54776bfd3f24057870474cfd83c2dfcd9e5a81. Raport źródłowy [AA-05–08](2026-12-08-AA-05-08-R3-S3-central-review.md), blob 3204f3ad01089c3121637d761600e98a22d3cd44. Wszystkie cztery bloby AA-05–08 na wejściu zgodne z diagnostyką (AA-07/08 potwierdzone niezmienione w końcowym odczycie). W tej iteracji zastosowano naprawy AA-05–06, AA-07/08 następna partia.

| Zgłoszenie | Wiersze wejściowe | Zapisana korekta |
|---|---|---|
| AA05-01 | 45–55,165–175,626–627 | r,s całkowite nieujemne, zakresy indeksów, ścisła normalność, szereg długości zero z jednym wyrazem i bez czynników. |
| AA05-02 | 227–232 | C_n dla każdego dodatniego całkowitego n jako addytywna grupa klas, odsyłacze do konstrukcji i klasyfikacji AA-01. |
| AA05-03 | 332–340 | Jawne dodawanie współrzędne w C_2×C_2, bez powtarzania ogólnej teorii AA-06. |
| AA05-04 | 549–556,945–955 | G dowolna grupa, indeksy całkowite, q_i i przeciwobraz, naturalne utożsamienie ilorazu podgrupy. |
| AA05-05 | 771–784 | n całkowite, pięć parami różnych punktów zbioru numerów, f zamiast e w podwójnych transpozycjach. |
| AA05-06 | 1012–1019 | Grupa symetrii kwadratu przez generatory i zachodzące relacje, bez przedwczesnej prezentacji. |
| AA06-01 | 249–258 | Grupy N,G,Q i typy strzałek, konwencja rozszerzenia Q przez N, grupa trywialna w zapisie addytywnym. |
| AA06-02 | 305–340 | Wielokąt w płaszczyźnie, grupa izometrii, całkowity n, zakres i, jawne działanie przez inwersję. |
| AA06-03 | 360–388 | Typy argumentów i grupy docelowej, homomorfizm phi, jawna definicja F_q i uzasadnienie odwracalności klas dla q pierwszego. |
| AA06-04 | 453–460 | Typy i oraz p w krótkim ciągu Q_8, reguły obu map. |
| AA06-05 | 627–636 | Skończony iloczyn podgrup Sylowa, w sformułowaniu pusty iloczyn jako grupa trywialna. |
| AA06-06 | 721–745 | Grupa A, n∈Z, a∈A, działanie i odroczenie aksjomatów do AA-08. |

Dodatkowe uzgodnienia z raportu diagnostycznego: AA-05 410–422 — równoważność uwzględnia wszystkie czynniki, a pominięcie wszystkich trywialnych po obu stronach zachowuje równoważność. Dowód Schreiera nadal paruje czynniki włącznie z trywialnymi. AA-06 489–509 — przeniesiono problem jednoznaczności podgrupy do F_q^× przez wykazany izomorfizm; dopisano elementarne wyprowadzenie ograniczenia liczby pierwiastków niezerowego formalnego wielomianu przez faktoryzację różnicy F(X)-F(a), ze stopniem d i indukcją. Zastosowano ramy rachunku współczynników z dowodu AA-04; pełna teoria pozostaje AA-11. Nie wprowadzano nowych twierdzeń bezpośrednio do katalogu i nie powielano pełnej konstrukcji pierścienia. Należy sprawdzić kanoniczne definicje F_q i dowodu o liczbie pierwiastków przy dalszej konsolidacji AA/TG, w tym archiwa (nie sprawdzono ich wyczerpująco). Dwie uwagi dodatkowe nie są doliczane do historycznego mianownika 145.

| Rozdział | Blob wejściowy | Blob końcowy | Commit | Zamiany |
|---|---|---|---|---:|
| AA-05 | 229981111a6344d58bc19cd2a8cea161fef66ee7 | ed23e18a5b4947121cc7789d950df6199cb2bff1 | 9566088c7ccb527ae6cf7b87dffdda814e9494c8 | 12 |
| AA-06 | 9986168862d3f576f5f6526eecba215c25a72f91 | b2784d36fb7000858512f786575f71d33d0f3d5a | d5573b73b147c2967289924273035b711f28656b | 12 |

Każda z 24 kotwic unikatowa; zapis odczytany zwrotnie i dokładnie zgodny. Na refie d5573b73b147c2967289924273035b711f28656b potwierdzono bloby AA-01–08, zachowano sekwencje środowisk i etykiet 36+21=57/57, 4/4 nowe cele ref istnieją w AA-01–08. Nie jest to stabilizacja, formalny DG-01 ani wykonawczy test resolvera.

## AA-01–04 i odbiór techniczny

Bloby AA-01–04 nadal zgodne z raportem konsolidacji 4176fb926dd3835ce3f9fcb4a508dcd5c71e7bcc. Zachowano wcześniejsze lokalne odbiory 31 jednostek i mapę 186 środowisk oraz 30 fragmentów tekstu. Nie nadano pełnego DK-01: mapa strukturalna i poprzednie zbiorcze odczyty nie stanowią jeszcze jawnego dowodu R3/S3 każdej jednostki. Uzgodnienie pozostałego pokrycia jest odroczone do odbioru końcowego, bez ponawiania zakończonych jednostek. Manifest LIE nadal blob 631f76e60068542596c721c5eb72e6b74f069249, nie zmienił się od nieudanego przebiegu manifestów 48172133387; brak dowodu usunięcia blokady. Nie zlecono kompilacji, nie kontrolowano PDF i nie modyfikowano formalnych rejestrów. Manifest AA wymaga ponownego odświeżenia po zakończeniu bieżącej partii.

Postęp napraw: 12/27 w AA-05–08, 34/145 pierwotnych zgłoszeń w całym AA (dodatkowe 4 jednostki AA-01–04 rozliczane osobno). Następny krok: zastosować AA-07–08 (15 zgłoszeń) i uzgodnić zapowiedź tensora nad pierścieniem nieprzemiennym, następnie odbiór napraw AA-05–08 według 2+1/1+1 i brakujące pokrycie DK-01. AA-09–26 odroczone.