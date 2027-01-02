# AA-05–08 — pierwszy odczyt naprawczo-stabilizacyjny (08.12.2026)

Właściciel AA-DK01-R3S3-2026-12-08. Przypięte wejście 417eddf67b6eb0b748f005fe9ce47def91b29991, plan 4044977ce403c41ae551d7e821da1e414faad4b5. Porównanie całych środowisk i niepustych fragmentów poza nimi względem fa54776bfd3f24057870474cfd83c2dfcd9e5a81 (przed naprawami AA-05–08). 42 zmienione środowiska i 8 zmienionych fragmentów tekstu ciągłego, nie 50 samodzielnych jednostek semantycznych. Raporty wejściowe: 3cdf75e77d03d3b5184f9c71292b241330c7b063 i c8cce40127498f65471873aa5c0e7c730fa72f3f.

## Mapa odczytu i zakres dalszego odbioru

Wiersze dotyczą wejściowych blobów tej iteracji. T oznacza teorię (sformułowanie wraz z zależnym dowodem, jeżeli istnieje), E przykład, P istotny fragment prozy. K oznacza korektę lub zmianę zależności w tej iteracji, O odczyt bez nowej korekty w sprawdzonym zakresie. O nie jest formalnym DK-01 ani automatycznym zaliczeniem T1/E1, jeżeli nie udokumentowano pełnej granicy jednostki. W szczególności rozliczamy dowód razem z twierdzeniem, nie podwajamy ich liczb.

| ID | Zakres wejściowy | Typ | Wynik | Uzasadnienie / następny odczyt |
|---|---|---|---|---|
| AA05-T01 | 45–59,61–78 | T | O | Indeksy całkowite, długość zero z jednym wyrazem, ścisła normalność, zgodność indukcji istnienia. |
| AA05-T02 | 169–231 | T | O | Permutacja indeksów, r=s=0, maksymalne normalne i porównanie multizbiorów. |
| AA05-P01 | 232–238; kontekst 239–263 | P | O | C_n z wcześniejszej konstrukcji, przypadek n=1 i cykliczność. |
| AA05-E01 | 344–354 | E | O | Współrzędne w C_2×C_2, rzędy elementów, czynniki kompozycyjne. |
| AA05-T03 | 424–488 | T | O | Równoważność z trywialnymi czynnikami, parowanie i usunięcie powtórzeń, długość zero. |
| AA05-T04 | 565–573; 575–600 | T | O | G, i,r, komutatory, indukcja dla abelowych ilorazów. |
| AA05-T05 | 632–673 | T | O | Skończoność, trywialna grupa, proste czynniki i rozwiązalność. |
| AA05-P02 | 787–818 | P | O | Pięć różnych punktów, podwójne transpozycje i kontekst A_n; zachowano historyczne rachunki. |
| AA05-T06 | 965–977; 978–990 | T | O | q_i, normalność przez indukcję, utożsamienie ilorazu podgrupy. |
| AA05-E02 | 1034–1055 | E | O | Generatory D_8 i relacje, centralny komutator, klasa 2. |
| AA06-T01 | 249–265; 267–308 | T | O | Typy ciągu, jądro, iloraz i przekrój, zgodność z półprostym. |
| AA06-E01 | 312–351 | E | K | Doprecyzowano, że D_{2n} nie jest izomorficzna z C_n×C_2 dla n≥3 (nieabelowość). |
| AA06-E02 | 371–411 | E | K | Konwencję F_q przeniesiono przed przykład, aby służyła także dalszemu lematowi. |
| AA06-E03 | 447–494 | E | O | Jawne i,p, typy macierzy, niesplitting przez rzędy. |
| AA06-T02 | 505–552 | T | K | Przeniesienie do F_q^×; c_j∈K, definicja ewaluacji i zgodność z iloczynem formalnym. |
| AA06-T03 | 670–681; 682–749 | T | O | Pusty iloczyn, warunki Sylowa, początek dowodu implikacji (3)⇒(1). Końcowy zakres dowodu wymaga potwierdzenia w następnym odczycie. |
| AA06-P01 | 765–802 | P | O | Działanie Z, zapowiedź tensora z konkretnym odsyłaczem; AA-18 obejmuje też nieprzemienne pierścienie. |
| AA07-P01 | 45–52 (fragment 31–52) | P | O | Obrazy iota, uzasadnienie różności w 209–219; diagram nie był odrębnie odbierany. |
| AA07-P02 | 70–80 | P | K | Jawne S jako zbiór przed konstrukcją rozłącznej kopii. |
| AA07-T01 | 81–93 | T | O | Alfabet, skończone słowa, sklejenie, inwolucja i przypadek pusty. |
| AA07-T02 | 104–114; 115–158 | T | K | Ustalenie w∈W(A) i stosu jako zredukowanej postaci przeczytanego prefiksu. |
| AA07-T03 | 160–171 | T | O | Zgodność redukcji ze sklejaniem. |
| AA07-T04 | 173–207 | T | O | Mnożenie, odwrotności, własność uniwersalna; korzysta z poprawionej definicji stosu, uzgodnić zależność. |
| AA07-P03 | 220–227; kontekst 209–219 | P | K | Wolna baza zdefiniowana przez własność uniwersalną zanurzenia. |
| AA07-T05 | 228–242 | T | O | Całkowite r,n, zliczanie słów dla r≥2, zgodne z nową konwencją F_r. |
| AA07-T06 | 343–371 | T | K | Jawne iota(s) i znaczenie [s] w abelianizacji. |
| AA07-P04 | 411–437; kontekst 401–410 | P | O | Pusta rodzina, wybrany czynnik i jednoznaczność izomorfizmu. |
| AA07-T07 | 438–458 | T | K | Rozróżnienie wszystkich słów i słów zredukowanych w czynnikach. |
| AA07-T08 | 991–1002; kontekst 982–990 | T | K | Składnia kwantyfikacji istnienia N; pełny wieloetapowy dowód Banacha–Tarskiego nie był tu ponownie odczytany. |
| AA07-T09 | 1021–1030 | T | O | Działanie, kwantyfikatory, odsyłacz do AA-03. |
| AA07-T10 | 1032–1036 | T | K | Puste części jawnie dopuszczone, pusta dziedzina z jedną pustą częścią. |
| AA07-T11 | 1041–1054 | T | O | Relacja na zbiorze potęgowym, składanie przez przecięcia; zależna od konwencji pustych części, uzgodnić. |
| AA07-P05 | 1056–1061 | P | K | Dwa skończone zbiory etykiet I,J, typ części, reguła mapy, pusty rozkład obu pustych zbiorów. Dodatkowy kontekst zależny spoza mechanicznie zmienionych fragmentów na wejściu. |
| AA07-T12 | 1062–1074 | T | O | Zbiór paradoksalny, indeksy i dwa cele; uzgodnić z poprawioną relacją etykietowaną, także E=∅. |
| AA07-T13 | 1076–1083 | T | O | Przenoszenie paradoksalności przez składanie, ta sama zależność. |
| AA07-P06 | 1189–1219 | P | O | Ciało F_3, wektory kolumnowe, wcześniejsze macierze i tabela; nie ponawiano rachunków historycznych. |
| AA07-T14 | 1220–1234 | T | K | Wektory u,v,x,y∈F_3^3 w dowodzie macierzowym. |
| AA07-T15 | 1251–1259; 1247–1263 | T | O | Działanie, orbita, stabilizator, swoboda, ustalenie przestrzeni. |
| AA08-E01 | 98–107 | E | O | Skalary i wektory, odwracalność niezerowego skalara. |
| AA08-T01 | 191–206; 207–230 | T | K | Obie rodziny w iloczynie, zero, odwrotność i aksjomaty współrzędne. |
| AA08-T02 | 232–241 | T | O | r=0, pusta suma, generowanie. |
| AA08-T03 | 242–260 | T | O | Iloraz Z^r, surjekcja, standardowe generatory. |
| AA08-E02 | 310–320 | E | O | Reprezentanci i dodatnie mianowniki. |
| AA08-T04 | 334–341; 358–360 | T | O | Całkowite potęgi p i podgrupa. |
| AA08-T05 | 343–398 | T | O | CRT/Bézout, skończony nośnik, przypadek grupy trywialnej. |
| AA08-T06 | 486–498; 499–541 | T | K | Dwie klasy w Prüferze, zakres k,ℓ oraz jawne zero. |
| AA08-E03 | 543–567 | E | K | Baza Z-modułu M, indeksy, jednoznaczność skończonych kombinacji. |
| AA08-T07 | 591–638 | T | K | Typ drugiej pary uniwersalnej i zakresy generatorów relacji. |
| AA08-T08 | 640–697 | T | K | Definicja klasy, całkowity parametr zmiany reprezentanta, uzasadnienie surjekcji przez generowanie prostymi tensorami. |
| AA08-E04 | 699–717 | E | O | Dane przykładów, prawy i lewy moduł w zapowiedzi AA-18; uzgodnić zależność po korekcie T08. |

Mapowanie robocze: AA-05 10, AA-06 7, AA-07 20, AA-08 12, razem 49 pozycji; liczba pozycji nie jest liczbą środowisk. Nie deklarować zakończonej pierwszej stabilizacji na podstawie samej mapy. Potrzebny jest ponowny czysty odczyt pozycji K i zależności, jawne rozliczenie T/E/P oraz brakujących części dowodów. Dodatkowe sugestie dotyczące grafów, aksjomatu wyboru i pozostałe konstrukcje w dowodach pozostają otwarte. Nie powtarzano historycznych obliczeń bez przyczyny.

## Zapisane poprawki

| Rozdział | Blob wejściowy | Blob aktualny | Commit | Kotwice |
|---|---|---|---|---:|
| AA-05 | ed23e18a5b4947121cc7789d950df6199cb2bff1 | bez zmian | — | 0 |
| AA-06 | b2784d36fb7000858512f786575f71d33d0f3d5a | a007898e9e1234058c027042ba7590767a237257 | 06bb282be42b7e02d0fc41c0335dcdb3b1f4ab61 | 5 (w tym 2 operacje przeniesienia bloku) |
| AA-07 | 5da7119790420eae539548399a5c1968d3ff95af | 2fd7f0d4eea8cf08bf97cac8f84e0286f95008e0 | e683031201acaba322d3e196b33470c0ae25494f | 10 |
| AA-08 | 73d53cc543392c1e357fbf7e901865f16668beb2 | dc82cdc3c9bc78ee9817744a6a4ac33c029489c3 | 6b80e6f08ae56d2374ce3aa48f59e2ccbba83a76 | 7 |

Kontrola po zapisie na 6b80e6f08ae56d2374ce3aa48f59e2ccbba83a76: 4/4 bloby, 173/173 etykiet, sekwencje begin/end zachowane, nowy cel aa:tw:abelian-tensor-universal istnieje. Odczyty zwrotne 3/3 nowych zapisów zgodne. 22 operacje lokalne; nie są 22 nowymi niezależnymi zgłoszeniami. Historyczny mianownik 145 utrzymany, 49/145 zgłoszeń z zastosowanymi poprawkami. Brak CI/PDF, nie zmieniono formalnych rejestrów i manifestu. Następny krok: czysty odczyt korekt AA-06/07/08 i uzgodnienie zależności, domknięcie mapy pierwszej stabilizacji AA-05–08. Formalny DK-01 i odbiór techniczny AA-01–04 pozostają otwarte.
