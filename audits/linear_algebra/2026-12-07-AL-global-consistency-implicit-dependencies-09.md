# AL — globalny audyt zależności niejawnych, etap 9 (07.12.2026)

Migawka 6919526844d73c32edd72365b39ab992edf5420b. AL-06–10: odczytano spisy jednostek i celowane fragmenty krytycznych dowodów na bieżących blobach. Inwentarz środowisk proof: 11+20+14+14+24=83; nie deklaruje ponownego pełnego audytu wszystkich 83 dowodów.

| Rozdział | Blob | Wynik kontroli krytycznych łańcuchów |
|---|---|---|
| AL-06 | c6d7e6cb8f07f6a3fdd8c2fd1310571d5d73e508 | PASS |
| AL-07 | a46d4d5447752bef389a711697654c8de3bd95e0 | PASS |
| AL-08 | b7f12d0427b8c5746d760457231836c04198ee47 | PASS |
| AL-09 | 56f2b42851c26ce0d328e40c1a9e1d38e39e79d3 | PASS |
| AL-10 | d248c1b2b36bbb3c6fe25e72c6f4793144ccc636 | Do doprecyzowania zakres AC |

- AL-06: definicja permutacyjna -> własności aksjomatyczne (parowanie także w char. 2) -> multiplikatywność bez dzielenia przez det B -> kryterium odwracalności z wcześniejszej eliminacji AL-05. Dowód nie wymaga późniejszych potęg zewnętrznych. Rozmiar zerowy zachowany.
- AL-07: baza dualna i skończone uzupełnianie bazy -> wymiar anihilatora i rozszerzenie funkcjonału; drugi anihilator korzysta z osobnej konstrukcji funkcjonału na obrazie, nie z własnej tezy. Izomorfizm przestrzeni dualnej ilorazu wynika z surjektywności i dobrej określoności na warstwach; bidualność oparta na ewaluacji i wymiarze, bez późniejszego twierdzenia Riesza.
- AL-08: wiersze 17–19 wyraźnie zapowiadają AL-10 i wykluczają założenie istnienia iloczynu tensorowego. Znak permutacji z AL-06, V* z AL-07. Naprzemienność implikuje antysymetrię w każdej charakterystyce; implikacja odwrotna wymaga char. !=2 i ma kontrprzykład nad F2.
- AL-09: diagonalizacja przez kongruencję oparta na wcześniejszej ortogonalnej sumie prostej i indukcji (char. !=2). Kryterium Sylvestera wykorzystuje prawo bezwładności, wyznacznik AL-06 i uzupełnienie kwadratu; nie zakłada późniejszego twierdzenia o dopełnieniu Schura z AL-16. Postać kanoniczna formy naprzemiennej wykorzystuje dwuwymiarowy blok J i jawny rzut; nie dzieli przez 2, działa także w char. 2.
- AL-10: konstrukcja F/N korzysta z przestrzeni funkcji o skończonym nośniku, liniowego rozszerzenia z bazy i własności uniwersalnej ilorazu; nie zakłada istnienia produktu w definicji F. Wyznacznik Kroneckera oparty na faktoryzacji, zamianie czynników i wyznaczniku blokowo diagonalnym, bez późniejszej teorii spektralnej. Hipoteza dodatnich rozmiarów przy kryterium odwracalności jest istotna i omówiona osobno. Ślad częściowy: jednostki macierzowe, wcześniejsza kontrakcja i ślad AL-07; niezależność od bazy nie jest założona, lecz wynika z bezbazowej linearyzacji.
- AL-10: cztery atlasref do AA-18 (własność uniwersalna, wymiar, prawostronna dokładność) i DG-03 (konstrukcja). Cele istnieją na blobach be03b5ffdaef6e8833da46e147799df82b0c322c, 206cda331f391b2ae8f46fe23e27796c3f6ac14d. Odsyłacze zwrotne AA-18 do bazy AL-10 i DG-03 do konstrukcji AL-10 są tematyczne; nie są przesłankami lokalnych dowodów. Zachować powtórzenia zgodnie z decyzją użytkownika.

## Uwaga o jawności hipotez
AL-10 prop:lin10-zerowanie (wiersze 298–337) dla dowolnych przestrzeni wykorzystuje thm:lin-istnienie-bazy-zorn (AL-01, jawnie AC); thm:lin10-iloraz (1479–1558) wybiera dopełnienie na podstawie thm:lin2-istnienie-dopelnienia (AL-02, jawnie AC poza wymiarem skończonym). Wstęp AL-10 nie deklaruje konwencji ZFC. Wyniki poprawne w ZFC, brak cyklu; należy jawnie wskazać AC w tych dwóch zakresach dowodowych lub udokumentować niezależną globalną konwencję. Nie sugeruje to, że AC jest konieczny dla samych tez w ZF. Konstrukcja F/N nie korzysta z wyboru bazy dowolnej przestrzeni. Drobna korekta hipotez wymaga lokalnej kontroli zmienionego zakresu, bez powtarzania reszty E3/DG-01.

## Stan
TeX i rejestry niezmienione; powtórzenia AL/DG odroczone. Brak zakazanych form w prozie w skanie wybranych rdzeni AL-06–10 (nie pełna kontrola symboli). Inwentarz krytycznej kontroli 10/28, 9 bez uwag, AL-10 z jednym problemem jawności AC w dwóch miejscach. Globalny resolver nadal otwarty. Następnie lokalne doprecyzowanie AL-10 i AL-11–15.
