# DA-19 — druga stabilizacja 4/4 oraz dwa lokalne odczyty S3-35/36

11.12.2026, DA-owner, podstawa odczytu `a2b59b47a9f282b44a16edaa53010cfeaed05ff4`, aktualny blob `0cc20f83bf66833406860002b2fd9b0dcec46f74` bez zmian. Odczyt aktualnego AGENTS, standardów, planu, rejestrów i raportów 02c/01d. Porównanie całego źródła z blobem 56860a15abf65fb415871951b0532764cf5d28e6 (commit 218a69f) wykazało dokładnie cztery zmienione wiersze: 1930–1932, 2092. Pozostałe źródło zgodne.

## Lokalne odczyty po naprawach S3-35/36
Pierwszy odczyt: 1868–1975 i 2090–2123. S3-35: regularność końcowego układu zapewnia częściową redukcję wszystkich elementów A-bar i S-bar, skończona suma ich zbiorów zmiennych jest dopuszczalnym X0; P0 zawiera h, t jest nową zmienną, przypadek h=0 i test stałej w bazie poprawne. S3-36: inicjalizacja z jednym stanem, wszystkie zakończone iteracje zastępują czynnik przez równy ideał lub przecięcie; usunięcie sprzecznej gałęzi i duplikatów jest neutralne. R3/S3/DG PASS w obu grupach.
Drugi odczyt: odrębna kontrola sformułowań i ich zastosowań względem rg-finite-algebraic-ring, rg-regular-radical (1220–1260, 1323–1345) oraz reguł kolejki (1708–1748) i końcowej konkluzji (2191–2198). Wybór X0 obejmuje też puste zbiory, dokładnie spełnia hipotezę X0 w Y0, zatem rozstrzyganie jedynki w skończonym ideale jest równoważne sprzeczności. Inicjalizacja oraz koniec każdej pełnej iteracji są jedynymi potrzebnymi punktami kontroli; test pustki przed pobraniem i ostatnia iteracja dają poprawne zastosowanie przy Q pustej. Treść obu sformułowań i dowód globalnego niezmiennika zgodne z nowym blobem. R3/S3/DG PASS w obu grupach. Dwa lokalne czyste odczyty, bez zmian. Pierwsza stabilizacja przywrócona 68/68 grup, druga sekcje 1–4 domknięta 46/68 grup.

## Sekcje 5–6, drugi odczyt, wiersze 2200–3091

| Jednostka / wiersze | R3 | S3 | Kontrola |
|---|---|---|---|
| 2200–2211, kontekst | PASS | PASS | odziedziczone założenia algorytmiczne |
| 2213–2261, nasycenie | PASS | PASS | h=0, lokalizacja dziedziny, homomorfizm podstawienia, usuwanie mianowników, suma geometryczna i n=0 |
| 2263–2278, bazy | PASS | PASS | dobry porządek, podzielność, pusta baza, zewnętrzny Buchberger |
| 2280–2329, kontrakcja algebraiczna | PASS | PASS | leksykograficzna eliminacja, podzielność, wyraz kasujący, malejące jednomiany, puste X/Z |
| 2331–2358, zwykła przynależność | PASS | PASS | niezmiennik f-g-r, oba kroki, reszta i zakończenie |
| 2360–2434, test konsekwencji | PASS | PASS | częściowe reszty, X_j w Y0, wspólny skończony pierścień, kontrakcja nasycenia, n=0 |
| 2436–2447, interpretacja | PASS | PASS | wszystkie rozszerzenia, f=1, reszta nie musi być zerowa |
| 2449–2502, rodziny zachowywane | PASS | PASS | L, R_L, A_L, S_L, R_{0,L}, lider a rodzina, puste L |
| 2503–2641, kontrakcja składowej | PASS | PASS | skończona eliminacja, dodatkowe zmienne i porównanie współczynników, różniczkowość i radykalność kontrakcji, oba kierunki nasycenia, powtórzone separanty, L puste, odziedziczony porządek i częściowa redukcja |
| 2643–2679, eliminacja układu | PASS | PASS | przecięcie kontrakcji, n=0, skończoność, nie zakłada się regularności reprezentacji |
| 2681–2694, interpretacja | PASS | PASS | dodatkowe G_{j,L}, L puste/pełne |
| 2696–2723, rzut i ewaluacja | PASS | PASS | dziedzina, przeciwdziedzina, pusta krotka, homomorfizm i derywacje |
| 2725–2783, równania projekcji | PASS | PASS | zgodność ewaluacji, wszystkie rozszerzenia, inkluzja, jawny warunek rozdzielania dla ustalonego E, domknięcie |
| 2785–2793, ograniczenia projekcji | PASS | PASS | brak utożsamienia projekcji z domknięciem i testem podnoszenia |
| 2795–2804, kontekst | PASS | PASS | radykalność, pierwszość, nieredundantność |
| 2806–2900, kryterium pierwszości | PASS | PASS | kontrakcja, rozszerzenie wielomianowe, właściwość, iloczyn częściowych reszt, Rosenfeld, przypadek sprzeczny/pusty |
| 2902–2910, granice testu | PASS | PASS | brak automatycznej rozstrzygalności pierwszości nad każdym efektywnym ciałem |
| 2912–2926, redundancja | PASS | PASS | indeksowane wystąpienia, puste przecięcie |
| 2928–2980, minimalne pierwsze | PASS | PASS | usuwanie zawierających, iloczyn, minimalność w obie strony, nieredundantność i jednoznaczność |
| 2982–3000, kryterium redundancji | PASS | PASS | inkluzja przecięcia, nieporównywalność tylko przy pierwszości, brak obietnicy algorytmu |
| 3002–3034, przypadki brzegowe | PASS | PASS | sprzeczność, zerowy ideał, puste F/H i przecięcie |
| 3036–3091, porządek i efektywność | PASS | PASS | niezależność ideału od porządku, ograniczenia złożoności, zakres analityczny |

Czysta partia: 892 wiersze, 8 dowodów, 22 grupy, 0 nowych R3/S3/DG. 18/18 celów ref (16 lokalnych, DA-11 da:thm:minimal-differential-primes, DA-12 da:thm:kolchin-closure — obie deklaracje potwierdzone). 5/5 bezpośrednich blobów zgodnych: DA-02 7b5a9bef7ad0ae3dda5a2fecd7638ca2c7b6b539, DA-10 e4c376aaec2144df516310bf939f1e5b5745a743, DA-11 cb3f47ddc352d97de914262e9361d6b1440f5e9f, DA-12 145a959374721b5f81ff33cd1ec6c51665337f76, DA-14 7f1513a7f591a5a2e99f20a0dc3a1552f410f032. Kontrola statyczna JS: 40/40 różnych etykiet, 22 dowody, prawidłowe zagnieżdżenie środowisk, zero środowisk przykładów/kontrprzykładów (nie zastępuje sceptycznej inwentaryzacji rachunków w tekście). Nie ponawiano odbioru zależności.

Obie rundy stabilizacji domknięte na aktualnym źródle: 4/4 partii, 6/6 sekcji, 22/22 dowodów, 68/68 grup każdej rundy, 3091/3091 wierszy wraz z 3 pustymi separatorami. Runda 2/2. Bez aktywacji, nowych przykładów, formalnych zmian rejestrów i CI/PDF. Brak checkoutu, wykonawczego CLI pilotażu i skanerów; produkcyjny resolver, pełne archiwa, ogólny właściciel Buchbergera pozostają otwarci. Weryfikacja cytowanych wyników zewnętrznych oparta na wcześniejszych odczytach repair-02/03, bez nowego PDF. Następnie odrębny sceptyczny odbiór 1/4 — sekcje 1–2 (7 dowodów), z inwentaryzacją E3/DG-01/DK-01.

Uzgodniono HEAD publikacji `22d1ed5e7c9180b53750749d4f242fa6a336a5b7`, bez zmian w DA ani standardach.
