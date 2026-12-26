# AT-36 — inwentaryzacja przykładów (09.12.2026)

Aktualny kandydat sources/pl/algebraic_topology_candidate/36-kobordyzmy-zespolone-i-formalne-prawa-grupowe.tex, blob 28e7cc8bfc6a146fb11b59d231ecd9544d4b6fc2. Siedem sekcji, 54 etykiety, 27 proof, 0 środowisk przyklad. Przegląd treści ciągłej wykorzystuje odczyty skeptical-01/02 na zgodnym źródle i ponowne rozpoznanie zakresów. Nie traktujemy braku środowiska jako automatycznego defektu i nie zaliczamy pustego 1+1.

## Istniejące rachunki ilustracyjne i przypadki szczególne
- Sekcja 1: stabilizacja o parzysty kowymiar, cylinder izotopii, pusta rozmaitość; są elementami dowodów i konstrukcji, bez samodzielnego przykładu.
- Sekcja 2: przestrzeń Thoma rzędu zero, znak permutacji bloku dwuwymiarowego, ściągnięcia produktowe; są elementami konstrukcji. Nie ma samodzielnego obliczenia kobordyzmu zespolonego.
- Sekcja 3: wiązka trywialna i zanik jej klasy Cherna, model Thoma O(1), zanik x^(n+1), skończone produkty; konstrukcje i dowody ogólne, nie ma konkretnego obliczenia pierścienia dla ustalonych wymiarów.
- Sekcja 4: rachunki rekurencyjne formalnej odwrotności i odwrotności składania; służą dowodom ogólnym, brak konkretnej pary praw i sprawdzenia aksjomatów.
- Sekcja 5: specjalizacja A_ij=0 do Z pokazuje niezerowość Lazarda, m=0 w bazie monomianów pokazuje pusty rozkład. Są fragmentami uzasadnień; nie ma tabeli niskich stopni ani porównania specjalizacji.
- Sekcja 6: obliczenie Delta(b_1), Delta(b_2) w dowodzie thm:at-mu-lazard-hopf; poprawność i pośrednie rozwinięcia zweryfikowane w 02c i skeptical-02. Dodatkowy argument jednoznaczności ścisłego izomorfizmu nad pierścieniem bez torsji nie jest kontrprzykładem ani oddzielnym przykładem. Brak konkretnego transportu prawa.
- Sekcja 7: q=2 i zeta=-1 w kryterium Cartiera, rekurencja Hazewinkela i wzór prawej jednostki; przypadki i rachunki służą uzasadnieniom ogólnym. Brak konkretnego prawa o wyznaczonej wysokości.
W istniejących fragmentach nie wykryto nowej koniecznej naprawy. Nie awansowano E3, nie zastępujemy dowodów przykładami.

## Propozycja ośmiu przykładów do zgody użytkownika
1. Sekcja 1: S^1 zanurzony standardowo w R^3 (trywialna normalna rzędu 2, jawna rama radialna i pionowa); RP^2 nie posiada stabilnej struktury normalnej, gdyż taka struktura daje orientację rozmaitości. Odróżnić istnienie od wyboru klasy.
2. Sekcja 2: punkty z dodatnią i ujemną orientacją indukowaną przez strukturę normalną w R^2 (standardowa struktura i sprzężona); ściągnięcia mają stopnie +1 i -1. Suma skończona podpisanych punktów odpowiada stopniowi. Wykorzystać istniejące twierdzenie PT i nie powielać jego dowodu.
3. Sekcja 3: E^*(CP^1×CP^2), konkretna baza sześciu monomianów i relacje X^2=Y^3=0, stopnie współczynników oraz przykład mnożenia. Bez ograniczania E do teorii parzystej.
4. Sekcja 4: F_a=X+Y i F_m=X+Y+XY nad przemiennym pierścieniem z jedynką, sprawdzenie aksjomatów, odwrotności -T i -T/(1+T), interpretacja formalnego iloczynu 1+T. Bez twierdzenia o ścisłej izomorficzności nad dowolnym pierścieniem.
5. Sekcja 5: klasyfikujące homomorfizmy L→Z dla obu praw z sekcji 4 (nie zakładać zachowania gradacji); obliczenie baz MU_0, MU_2, MU_4, MU_6, MU_8 przez rozkłady m. Nie identyfikować generatorów z konkretnymi rozmaitościami.
6. Sekcja 6: transport addytywnego prawa przez f(T)=T+aT^2 nad Z[a], współczynnik mieszany 2a do stopnia drugiego i odwrotność do stopnia trzeciego; połączyć z istniejącymi wzorami Delta(b_1), Delta(b_2), bez ponownego dowodu całego algebroidu.
7. Sekcja 7: p l_1=v_1, p l_2=v_2+l_1 v_1^p; w V⊗Q rozpisać l_1=v_1/p, l_2=v_2/p+v_1^(p+1)/p^2. Wyjaśnić brak uprawnienia do dzielenia przez p w V i po specjalizacji do F_p.
8. Sekcja 7: wysokość praw addytywnego i multiplikatywnego nad ciałem charakterystyki p: [p]_a=0, [p]_m=(1+T)^p-1=T^p; wysokości nieskończona i 1, brak izomorfizmu, w tym przypadek p=2.

## Kontrola zakresu
Celowanie w aktywne źródła: AT-17 (chapters/pl/algebraic_topology/17-widma-i-uogolnione-teorie-kohomologii.tex, d473cdd6899b867b9b1708bb5544e8769bea19e6), AT-18 (18-konstrukcja-pontriagina-thoma-i-podstawy-teorii-kobordyzmow.tex, 630d1ebf12aab97f44bf6f1e78ab8e95cce8d9e8), ALG-07 (1004f3fa268c47cc41c6d64545b593556a28e6b4), DG-19 (b8318c2d0472c73df83520e7d3084bcc77248244). Przejrzano tytuły przykładów i celowane terminy; nie wykryto identycznych propozycji, lecz pełny skan archiwów otwarty. Przykład stopnia w AT-18 dotyczy ogólnej konstrukcji PT; proponowany AT-36 ma ograniczyć się do zespolonej struktury normalnej i znaku. Korekta ewidencyjna: właściciel pięciu odsyłaczy widmowych to AT-17 (nie AT-31), zgodnie z material-inventory; dwa odsyłacze PT potwierdzone także w kanonicznym pliku AT-18, nie tylko monolicie.
AGENTS §3 i AUDYT_PRZYKLADOW wymagają zgody na dodanie nowych przykładów; propozycje nie są jeszcze treścią TeX ani wykonanym audytem 1+1. Zachowano sceptyczny odbiór teorii, bez zmian źródła, formalnych awansów, CI/PDF. Następnie po zgodzie dopisać przykłady partiami, wykonać jednorazową weryfikację rachunków i odbiór 1+1; równolegle domknąć przegląd archiwów. 
