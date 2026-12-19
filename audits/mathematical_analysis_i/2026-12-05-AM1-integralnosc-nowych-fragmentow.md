# AM1 — integralność dołączonych fragmentów, rozmieszczenie i zależności

05.12.2026. Audyt celowany na migawce e61e82d8275a7d0f0be734d2c0ae2a4b219f2858; przy zapisie c0658ac993f4e7e749a0892a601cf095efac06d2 wszystkie 37 blobów aktywnych rozdziałów AM1 są identyczne z migawką. Nie jest to globalny odbiór spójności całego skryptu ani powtórzenie E3/DG-01 wcześniejszych dowodów. Kontrola źródłowa i semantyczna dotyczy ośmiu zmienionych rozdziałów oraz ich zależności. Nie zmieniano TeX.

| Rozdział | Aktualny blob |
|---|---|
| AM1-09 | `448446410d5cd31bcf3dd46ed52cbad84ad88065` |
| AM1-18 | `d7729f36ef223841b960698843b81bd1262d8693` |
| AM1-19 | `75fac5dc7866e941e7124f0ec573d4740cf051c8` |
| AM1-22 | `e9a72dcd38f3bbfc8cbead917d136d2fdcf82277` |
| AM1-30 | `06837c07030ae431fb3a766e401654432057fb9e` |
| AM1-31 | `e354404a7e6fd88b47c7c44144361393a00419d8` |
| AM1-33 | `34cf004e79f95367e2dede975ae88e464025457a` |
| AM1-35 | `ac83f1c013bfc810e5fd4df94eadf6b19236d7f4` |

## Rozmieszczenie i pokrycie
- AM1-09: po kryteriach ilorazowym i pierwiastkowym umieszczono Kummera, Raabego, Gaussa i Bertranda w postaci harmonicznej (sekcja od w. 242, przed przykładami kontroli błędu). Odsyłacz do późniejszej postaci logarytmicznej (w. 549) jest zapowiedzią, nie przesłanką. Dowody nie wymagają logarytmu.
- AM1-18: po szeregach potęgowych (w. 500) umieszczono aproksymację jednostajną (w. 658) i Bernsteina (w. 728), przed dalszymi zastosowaniami (w. 898). Używa własności funkcji ciągłych i zbieżności jednostajnej, bez różniczkowania i całkowania. Przykład lipschitzowski zapowiada pochodną w AM1-21, nie używa jej. Pięć dalszych odsyłaczy do AM1-22/30 ma charakter tematyczny. Sześć przeniesionych etykiet Bernsteina/Weierstrassa nie występuje jako deklaracje w aktualnym AM2-12 (59889a6f40f309d3f4f4715b877c8a36a00c8e40); Stone–Weierstrass pozostaje w AM2-12.
- AM1-19: konstrukcje exp, log, sin i cos opierają się na AM1-18, nie na różniczkowaniu szeregów z AM1-22. Lemat H_n ~ log n i postać logarytmiczna Bertranda są po konstrukcji logarytmu i podstawowych granicach, korzystają z harmonicznej postaci AM1-09. Wykresy exp/log i potęg przed sekcją trygonometryczną, sin/cos w sekcji monotoniczności, trzy wykresy tan/cot i odwrotności w sekcji cyklometrycznej, cztery hiperboliczne przed granicami, rysunek zespolony po twierdzeniu o postaci trygonometrycznej i przed pierwiastkami. Wykresy nie stanowią przesłanek dowodów; kontrola składu PDF i aplikacji pozostaje otwarta.
- AM1-22: twierdzenia o różniczkowaniu ciągów i szeregów (w. 211) po Lagrange'u i własnościach pochodnej. Dowód granicy pochodnych wykorzystuje Lagrange'a oraz jednostajne kryterium Cauchy'ego z AM1-18, nie podstawowe twierdzenie rachunku całkowego. Twierdzenie o pochodnej szeregu potęgowego wykorzystuje Cauchy'ego–Hadamarda i kryterium Weierstrassa z AM1-18, a nie konstrukcję późniejszych funkcji specjalnych.
- AM1-30: blok całkowania ciągów/szeregów (w. 453) po Darboux, liniowości, własnościach całki oraz Newtonie–Leibnizu; dowód granicy jednostajnej jest niezależny od późniejszych zastosowań parametrycznych. Przeniesiony kontrprzykład ruchomego piku jest przy właściwym twierdzeniu. Reprezentacje całkowe log i arctan następują po rachunku całkowym i znanych pochodnych. Odsyłacz do Lebesgue'a w sekcji Jordana jest zapowiedzią.
- AM1-31: Euler–Maclaurin (w. 80–322) po całkowaniu przez części i podstawieniu, przed funkcjami wymiernymi. Konstrukcja Bernoulliego korzysta z Newtona–Leibniza, jednoznaczności funkcji pierwotnej i podstawienia; okresowe przedłużenie B1 nie jest globalnie różniczkowane. Wzór i reszta nie wymagają wzoru Stirlinga, a przykład H_N nie zakłada wcześniejszego istnienia stałej Eulera–Mascheroniego.
- AM1-33: w pierwszej sekcji zastąpiono przeniesiony dowód odsyłaczem do AM1-30; pozostawiony wniosek parametryczny ma odrębne hipotezy (punkt skupienia i jednostajna granica względem parametru) oraz dowód. Przeniesiony kontrprzykład wskazany odsyłaczem, bez duplikacji dowodu.
- AM1-35: metoda Laplace'a i wzór Stirlinga (w. 273–477) po Gamma, Beta, Wallisie i całce Gaussa, przed Fresnelem. Dowód używa wcześniejszej całki Gaussa, Taylora, Lagrange'a, asymptotyki i oszacowań całek; nie ma zależności od późniejszych funkcji specjalnych ani wzoru Eulera–Maclaurina. Ośmiu zmienionych zastosowań szeregów nie należy ponownie audytować w całości; celowane uzgodnienie poniżej.

## AM1-35 — pokrycie wcześniejszej poprawki odsyłaczy
Porównano osiem rzeczywistych hunks w commicie 2fe764bc68d0eb7fe93990f523367fc4374aa623 z aktualną treścią oraz hipotezy AM1-22/30.
1. erf (w. 237): majoranta M^(2n)/n!, wielomiany ciągłe, M>|x|, orientacja dla x<0 i odrębny x=0. Zastosowanie całkowania wyrazowego uzasadnione.
2. Bessel (w. 912): zachowana majoranta każdego rzędu na [-M,M], M>=1, iloraz majorant dąży do zera, wartości w zerze zbieżne. Usunięty lokalny dowód odpowiada kanonicznemu wnioskowi o różniczkowaniu, a nie nowej tezie.
3. Digamma/poligamma (w. 1057,1065): punktowa granica L_N z wcześniejszego wzoru Eulera dla Gamma; zbieżność L_N(c), jednostajność L_N' przez d/n² i zbieżność stałych H_N-log N. Dalsze pochodne mają majoranty m!/n^(m+1), w punkcie 1 szeregi zbieżne; składnik n=0 jest jawnie wyodrębniony. Nie korzysta z późniejszego twierdzenia o stałych Ei/Ci.
4. Ei (w. 1139): szereg po odjęciu 1 i podzieleniu przez t ma w zerze ciągłe przedłużenie z wartością 1; majoranta M^(n-1)/n!, przedział między 0 i x, orientacja. Definicja c nie wymaga jeszcze jego identyfikacji.
5. Dzeta (w. 1272): dla każdego c>1 i 0<delta<c-1 zachowana majoranta n^(-c+delta) po ustalonej liczbie różniczkowań; zbieżność w s=2.
6. Polilogarytm (w. 1340,1345): promień 1, różniczkowanie wewnątrz, całkowanie szeregu geometrycznego między 0 i x; wartości brzegowe rozpatrzone oddzielnie. Brak użycia twierdzeń o pochodnych na brzegu promienia.
7. Airy (w. 1479): rekurencja dla trzech klas modulo 3, zbieżne majoranty po kolejnych różniczkowaniach, zbieżność w zerze; dwa zastosowania wniosku uzasadniają równanie i dane początkowe. Jednoznaczność rozwiązania ma osobny argument, bez założenia analityczności każdego rozwiązania.
8. Funkcje hipergeometryczne (w. 1708): jawne rozróżnienie szeregu skończonego i nieskończonego, iloraz współczynników wyznacza promień 1 lub +infty, różniczkowanie we wnętrzu; zachowano rachunek rekurencji.

Wynik celowanego uzgodnienia: wszystkie osiem zastosowań poprawne, bez koniecznej poprawki matematycznej. Pokrycie tego zakresu można połączyć z wcześniejszymi audytami AM1-35 i raportem Laplace/Stirling. Nie stanowi to formalnego E3/DG-01 całego aktualnego wydania.

## Odsyłacze i cykliczność
W ośmiu zmienionych rozdziałach 254 etykiety, brak kolizji w tej grupie. W 17 rozdziałach (zmienione i główne zależności) 406 etykiet bez kolizji; 433 wystąpienia odsyłaczy ref/eqref/autoref/cref/Cref/pageref z ośmiu zmienionych rozdziałów. Pozostałe 40 różnych etykiet znaleziono w 13 dodatkowych rozdziałach, wszystkie cele znalezione w 30 sprawdzonych źródłach. Skan nie dowodzi globalnej unikatowości etykiet w całej bibliotece. Automatyczna analiza jawnych odsyłaczy z 229 środowisk proof w 17 rozdziałach: 315 krawędzi do znanych celów, brak wykrytego cyklu. To kontrola pomocnicza (przypisanie dowodu przez najbliższą poprzednią etykietę), nie formalny graf wszystkich zależności pojęciowych; zweryfikowano ręcznie wymienione powyżej nowe zależności. Dwa pozorne wyprzedzenia eqref w dowodzie wzoru granicznego Gamma dotyczą wzoru w tym samym dowodzie. Zapowiedź identyfikacji c0 w dowodzie asymptotyki Ci (AM1-35 w. 648) następuje już po udowodnieniu tezy z nieokreśloną stałą; późniejsza identyfikacja korzysta z wcześniejszej poligammy, Gamma i całek parametrycznych. Nie ma cyklu. 
Starsza rzeczywista zależność wyprzedzająca: AM1-23, ma1:thm:ck-initial-data-isomorphism, odwołuje się jawnie do podstawowego twierdzenia rachunku całkowego AM1-30. Sprawdzono dowód tego ostatniego: używa ograniczoności, addytywności, oszacowania całki i ciągłości, nie izomorfizmu C^k. Wzór Newtona–Leibniza oparty na Lagrange'u również jest niezależny. Nie ma tu cyklu, ale kolejność prezentacji może być rozważona przy końcowym globalnym audycie; nie przenoszono starego twierdzenia bez potrzeby. 
W zmienionym zakresie nie znaleziono cykli ani błędnego miejsca integracji. Nie przeprowadzono globalnego przeszukania archiwów ani całej biblioteki.

## Odbiór techniczny
CI dla migawki e61e82d8275a7d0f0be734d2c0ae2a4b219f2858: AM1 47514358980 PASS, job 145656463966 (regresje, bootstrap, RTPC, kompilacja, oba artefakty PASS); bramka notacyjna 47514358984 PASS, terminologia 47514358976 PASS. PDF artifact 15929904009, diagnostyka 15930323380, oba nieprzeterminowane. Nie pobrano i nie obejrzano binarnego PDF przez konektor. Formalne E3/DG-01 aktualnego wydania pozostają otwarte do wizualnego odbioru i uzgodnienia rejestrów. Nie zmieniano AM2 ani kodu aplikacji. Globalny audyt całego AM1 pozostaje osobnym etapem.
