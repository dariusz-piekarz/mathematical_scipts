# ALG — rewalidacja historycznych zależności, partia 03 (07.12.2026)

Migawka 00bb2ce8ab79eab5a3df4afc32a7a50d354f18fe. Domknięcie wykazu ALG-dependency-snapshot-reconciliation.json, po partiach 01 i 02. Wszystkie aktualne bloby sześciu badanych źródeł są zgodne z wykazem. Bez ponawiania pełnych E3/DG-01.

## Porównanie jednostek

Porównano całe bloki deklaracji oraz bezpośrednio następujące bloki proof, normalizując białe znaki i pomijając komentarze. 23/23 porównań identycznych. Dodatkowo osobno porównano opóźniony dowód tw:weak-NS, którego nie obejmuje automat przypisujący tylko bezpośrednio następujący proof; dowód jest identyczny znak w znak (1523 znaki). Nie wliczamy tego dowodu drugi raz do liczby celów.

| ALG | Stary blob | Aktualny blob | Odbiorcy ALG | Cele | Identyczne |
|---|---|---|---|---:|---:|
| 19 | 1fd41293caa8024a513e6275efa6aa979bbc5403 | de1fe2554133c555c0bf86ab751fa3e0f874cf98 | 20 | 3 | 3 |
| 01 | 686bffdb8beaa1ced08cef374189c581b526ac1c | 4ec44141b30fb14f5920038d2b1f2737068cef99 | 21 | 2 | 2 |
| 06 | 4e0abcf9bc487a7950e2aba5bd21159e9efaa84e | 215f17ad2c6539d97fcbe3b325dc3b7c27dc4317 | 21 | 1 | 1 |
| 20 | 858838fd5b94ac132e5f94320e3febdce69ae0d0 | fc65b9d0f923fb72920b8bca571918910ebe99da | 21, 24 | 15 | 15 |
| 22 | 3f5a4c4fac988be73483cbc02412d5048bf4eb41 | eadcf2bc22b3cd529554f3e3d3ebe99c9d060a31 | 23 | 0 | 0 |
| 23 | bcbb12e7656ac543d3b5fd7438b95c4e4c6c7637 | d2d1ce5a8eb8edcaa580bc49705aad5d025a5bc9 | 24 | 2 | 2 |

## Rozliczenie zastosowań

- ALG-01: tw:hilbert-basis i tw:weak-NS zachowane. Odrębnie odczytano dowód słabego twierdzenia Hilberta o zerach: właściwy ideał zawiera się w maksymalnym, ciało reszt jest skończenie generowaną k-algebrą, a lemat o rozszerzeniu trywialnym nad algebraicznie domkniętym k daje L=k. ALG-21 stosuje do niezerowych algebr skończonego typu nad algebraicznie domkniętym k; twierdzenie Hilberta o bazie stosuje do pierścienia wielomianów nad ciałem. Zmiana odsyłacza AA-21→TG-02 w ALG-01 nie zmienia tych wyników.
- ALG-06: st:ga6-hirzebruch identyczny. ALG-21 przyjmuje konwencję rzutowienia jednowymiarowych ilorazów; identyfikacja z powierzchnią Hirzebrucha jest wskazana w charakterystyce zero, a własna konstrukcja toryczna działa nad każdym rozpatrywanym k. Nie rozszerza się automatycznie hipotez cytowanego wyniku.
- ALG-19: ga:def:abelian-variety, ga:ex:abelian-affine-obstruction i ga:st:abelian-fibres identyczne. ALG-20 porównuje grupy właściwe z afinicznymi, przyjmuje oznaczenia grup addytywnej i multiplikatywnej, a opis włókien homomorfizmów grupowych rozwija samodzielnie na poziomie schematów, bez zakładania przemienności. Zmienione uzasadnienia mnożenia, polaryzacji i zupełnej redukowalności z partii C nie są tymi cytowanymi jednostkami.
- ALG-20: 15/15 bloków zachowanych. ALG-21 stosuje definicje torusa, charakterów, działania i stabilizatora, parowanie krat, opis homomorfizmów schematów diagonalizowalnych i lokalnie domkniętych orbit; porównanie wymiaru orbity wskazuje rachunek stopnia przestępności. ALG-24 stosuje algebrę Hopfa i reprezentacje przez komoduły, rozkład wagowy grup diagonalizowalnych, istnienie domkniętej orbity we włóknie, wymiar orbity i definicję reduktywności. Rozróżnienie reduktywności i reduktywności liniowej zachowane. Zmiany dwóch zapowiedzi w sekcjach rozkładu Bruhata nie dotyczą cytowanych wyników.
- ALG-23: ga:def:hilb-quot-schemes oraz ga:thm:quot-grothendieck identyczne. ALG-24 przyjmuje reprezentowalność i rzutowość Quot jako wynik cytowany, z ustalonym schematem rzutowym, snopem i wielomianem Hilberta. Nie wywodzi reprezentowalności z rachunku przestrzeni stycznej.

## Zależność ALG-23 od ALG-22 bez kwalifikowanego celu

Odczytano wstęp ALG-23, pełne dowody ga:thm:quot-tangent i ga:cor:hilb-tangent oraz zakończenie rozdziału. Jedyna wzmianka ALG-22 znajduje się w ostatnim zdaniu (linia 1159): teoria przeszkód służy do badania podnoszenia deformacji na wyższe rzędy. Jest to informacja o zakresie kolejnej teorii, nie użyta przesłanka.

Dowód stycznej Quot korzysta z reprezentowalności, zmiany bazy ilorazu, kryterium płaskości nad liczbami dualnymi z ALG-18 oraz elementarnej konstrukcji podmodułu z warunkiem q(b)=phi(a); odwrotność i liniowość sprawdzono bez odwołania do kompleksu kotangensowego, Ext lub teorii przeszkód. Wniosek o Hilbercie korzysta z Hilbert–Quot i faktoryzacji przez I/I². Porównanie znaku i snopa normalnego dotyczy ALG-18, nie ALG-22. Zmiany ALG-22 to terminologia i odsyłacz porównawczy do kryterium Koszula w ALG-17; nie modyfikują tych argumentów. Historyczny wpis ALG-22 jako zależność ALG-23 klasyfikujemy zatem jako zachowawczy/tematyczny, bez stwierdzonej krawędzi dowodowej w obecnym zakresie. Nie usuwamy wpisu historycznego.

## Wynik

W tej partii 6/6 par źródłowych, 7/7 wpisów odbiorca–zależność–dawny blob, 23/23 pozycji etykiet. Odczytano 35 wystąpień kwalifikowanych odsyłaczy (ALG-20: 3, ALG-21: 21, ALG-24: 11), osobno informacyjną wzmiankę w ALG-23. Łącznie z partiami 01 i 02: 19/19 historycznych par źródłowych, 32/32 wpisów zależności, 80 pozycji etykiet. W zbadanym zakresie nie stwierdzono regresji zastosowań.

To zamknięcie kolejki historycznych różnic na migawce z wykazu, nie pełne zatwierdzenie wszystkich dowodów, zależności niejawnych ani nowych własnych blobów. Nie zmieniano aktywnego TeX, rejestrów E3/DG-01 ani historycznych map. Następnie uzgodnienie aliasów KAT/CAT i TG, pełny resolver zewnętrznych kwalifikowanych odsyłaczy, kontrola przechodnich przesłanek oraz rewalidacja zmienionych jednostek z partii A–C; synchronizacja monolitów/manifestów, CI i PDF.
