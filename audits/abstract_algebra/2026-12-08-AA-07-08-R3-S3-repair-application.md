# AA-07–08 — zastosowanie napraw R3/S3

Właściciel AA-DK01-R3S3-2026-12-08. Przypięte wejście bb5ad4ec1ffff84e95878f78df94618df14bdfd5. Raport diagnostyczny [AA-05–08](2026-12-08-AA-05-08-R3-S3-central-review.md), blob 3204f3ad01089c3121637d761600e98a22d3cd44. Wszystkie 15 zgłoszeń tej podpartii objęto zapisanymi korektami.

| Zgłoszenie | Zakres wejściowy | Zapisana korekta |
|---|---|---|
| AA07-01 | 45–49 | Elementy abstrakcyjnej grupy jako obrazy iota, uzasadnienie różności odroczone do konstrukcji. |
| AA07-02 | 70–102,148–170 | Inwolucja alfabetu, słowa i sklejenie, red z jawną dziedziną i przeciwdziedziną, pusty stos, typ iota. |
| AA07-03 | 206–213,346–350 | F_r dla r całkowitego nieujemnego, r=0,1, różne symbole, skończona ranga. |
| AA07-04 | 321–327 | Rodziny o skończonym nośniku, wektory e_s, izomorfizm na klasach obrazów generatorów. |
| AA07-05 | 384–405,407–426 | Wybór i_0 tylko dla niepustej rodziny, x,y w czynniku, całkowita długość słów. |
| AA07-06 | 959–966 | N dodatnie całkowite, typy f_i,Q_i,v_i,x i zakres indeksów w Banachu–Tarskim. |
| AA07-07 | 985–991,996–998,1013–1023 | Kwantyfikatory działania, odsyłacz do AA-03, indeksy skończonych rozkładów, relacja na podzbiorach i kopiach etykietowanych, typy zbiorów paradoksalnych. |
| AA07-08 | 1133–1163,1188–1190 | Ciało F_3, wektory i macierze, alfabet i długość słowa, typy orbit/stabilizatorów. |
| AA08-01 | 98–107 | Typy V,K,r,v w porównaniu z przestrzenią wektorową. |
| AA08-02 | 191–199 | Rodzina indeksowana zbiorem I, współrzędne, nośniki, podgrupa i przypadek pusty. |
| AA08-03 | 225–238 | Całkowity nieujemny r, pusta suma, Z^0, iloraz grupy addytywnej. |
| AA08-04 | 297–307,321–341 | Całkowite reprezentanty ułamków, dodatnie mianowniki, indeksy p-pierwotne, skończony iloczyn dla grup skończonych. |
| AA08-05 | 470–477,522–539 | Zakresy n,k, domknięcie grupy Prüfera, kryterium bazy z odsyłaczem do AA-16, reprezentacje ułamków. |
| AA08-06 | 563–574 | Definicja tensora prostego i jedyność izomorfizmu zgodnego z mapami uniwersalnymi. |
| AA08-07 | 607–617,618–659 | Podgrupa mB jako obraz homomorfizmu, reguła naturalnego izomorfizmu na tensorach prostych, zakresy m,n,a,b. |

Uzgodnienie dodatkowe AA-08 671–674: dla R z jedynką, niekoniecznie przemiennego, tensor wymaga prawego R-modułu M i lewego R-modułu N; wynikiem jest grupa abelowa, bez gwarantowanego kanonicznego działania R. Zweryfikowano kanoniczne sformułowanie AA-18 15–62 (blob be03b5ffdaef6e8833da46e147799df82b0c322c) oraz definicję modułu wolnego AA-16 229–252 (blob c0ccd6903a604d28fa98c2e536dae5643c2561ef). Nie modyfikowano tych rozdziałów. Uzgodnienie nie jest nowym twierdzeniem ani nowym identyfikatorem zgłoszenia. Przy stabilizacji AA-07 sprawdzić w szczególności konwencję pustych części rozkładu, zgodność rozszerzonej relacji etykietowanej, termin wolnej bazy i odsyłacze do grafów; dodatkowe sugestie z diagnostyki nie zostały automatycznie uznane za defekty.

| Rozdział | Blob wejściowy | Blob końcowy | Commit | Zamiany |
|---|---|---|---|---:|
| AA-07 | 5bbcb4c5e4a479a6cec0582dde10ead4a662566e | 5da7119790420eae539548399a5c1968d3ff95af | a55e49620eddfaa8d2122aa625013a7ff808a520 | 21 |
| AA-08 | 83742f470da1914f5e7da1b8a8f7bf03bbb17f0f | 73d53cc543392c1e357fbf7e901865f16668beb2 | d1fd1e5d73a435a36b2ecceb5f10a0c699421a70 | 16 |

37 jednoznacznych kotwic w zapisanym pakiecie. Pierwsze dopasowanie AA-08 zakończyło się bez zapisu z powodu różnicy wcięcia wzoru; poprawiono kotwicę i ponownie zweryfikowano wszystkie 16 zamian. Odczyt zwrotny zgodny w 2/2 plikach. Etykiety 85+31=116/116 i sekwencje begin/end zachowane. Nowe cele ref 3/3 istnieją (aa:def:dzialanie, aa:def:modules-free, aa:tw:tensor-universal). W końcowym odczycie d1fd1e5d73a435a36b2ecceb5f10a0c699421a70 potwierdzono też niezmienione bloby AA-01–06 oraz AA-16/18. Nie powtarzano rachunków historycznych, nie wykonano resolvera aplikacji, CI ani kompilacji.

## Bilans

AA-05–08: zastosowano 27/27 pierwotnych zgłoszeń, 61 zamian (24+37); zachowano 173 etykiety (57+116), 7 nowych celów ref istnieje (4+3). Globalnie AA 49/145 pierwotnych zgłoszeń ma zastosowane poprawki; dodatkowe jednostki AA-01–04 rozliczane osobno. Nie jest to formalne zamknięcie. Stabilizacja AA-05–08, przykłady, pełne pokrycie konstrukcji w dowodach i DK-01 pozostają otwarte. Manifest AA wymaga aktualizacji przed końcowym CI; nie zmieniano formalnych rejestrów. Następny krok: pierwszy odczyt naprawczo-stabilizacyjny AA-05–08, z mapą rzeczywistych zmienionych jednostek i dodatkowych zależności, następnie 2+1/1+1. Do technicznego odbioru AA-01–04 wrócić po weryfikacji blokady LIE.