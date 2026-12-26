# AM2-17–20 — lokalna rewalidacja DK-01, część 1 (12.12.2026)

Właściciel zakresu według planu: AM2-DK01-R3S3-2026-12-11. Podstawa: AGENTS.md §5.1, trzy raporty diagnostyczne wymienione w 2026-12-12-AM2-17-20-R3-S3-repair.md (commit c7da0758e6649a7cc08d601f6a5102e55c34637e). Przed pracą cztery bloby naprawcze zgodne z raportem. Zachowane historyczne odbiory merytoryczne, bez nowego E3/DG-01.

## AM2-18

Blob diagnostyczny 9c29df852c7597b763131b678456ca76325834c1; blob po partii napraw 5527aa4850dfa3ae2dcaced27817296e47e4af1e; po lokalnej korekcie 2b379ccb347a4134b74dba32e96bb8d3051a77ab, commit 4e3cc27a5a9d0babb47376891f66102e584b3f85. Odczytano sformułowania i argumenty całego zmienionego źródła (586 wierszy przed ostatnią korektą; zakresy poniżej w numeracji diagnostycznej), bez ponownego wykonywania listingów i rysunków ani ponownego pełnego audytu.

| Zakres diagnostyczny | R3 lokalnie | S3 lokalnie | Kontrola |
|---|---|---|---|
| 12–32 | PASS | PASS | T_{m,p}, reszta, małe o i przypadek E=0 |
| 33–38 | PASS | PASS | Składnik j-jednorodny, stopień j tylko dla niezerowego |
| 39–50 | PASS | PASS | Istnienie iterowanej pochodnej, brak wymogu ciągłości ostatniej pochodnej |
| 51–103 | PASS | PASS | Indukcja w przestrzeni operatorów, norma reszty, zastosowanie nierówności o wartości średniej na odcinku |
| 104–136 | PASS | PASS | Usunięto obce t,I,γ ze stwierdzenia o jednoznaczności; dowód przez ograniczenie do prostych i symetryzację pozostaje poprawny |
| 137–158 | PASS | PASS | Dziedzina g, punkty niezerowe, ciągi do zera |
| 159–195 | PASS | PASS | Dziedzina f, wielomian zerowy, rozróżnienie reszty Peana i drugiej pochodnej |
| 196–210 | PASS | PASS | Odcinek w U, całka Riemanna w F |
| 211–259 | PASS | PASS | Przeniesiono konwencję γ^(0)=γ do właściwej indukcji, jawne typy pochodnych krzywej, zupełność F |
| 260–279 | PASS | PASS | Normy F i L^m, zakres L,β, parametru t |
| 280–324 | PASS | PASS | Skończone supremum na odcinku, całki Riemanna, poprawność oszacowań |
| 325–366 | PASS | PASS | Skalarna reszta Lagrange'a, dziedziny γ i φ, iteracja Rolle'a |
| 366–374 | PASS | PASS | Funkcjonał rzeczywisty i punkt pośredni zależny od funkcjonału |
| 374–395 | PASS | PASS | Krzywa do R² i rozróżnienie całek skalarnych i wektorowych |
| 396–429 | PASS | PASS | Wielowskaźniki i współczynnik m, całka w F |
| 429–452 | PASS | PASS | Wartości pochodnych w zerze, norma euklidesowa, reszta |
| 453–470 | PASS | PASS | Przybliżenie afiniczne, bez nieuprawnionego wniosku o gładkości wykresu |
| 471–493 | PASS | PASS | Hessian i typy wielomianów i reszty |
| 494–568 | PASS | PASS | Zakres wykresów i przekrojów w podpisie; kod i rysunki bez wykonania |
| 569–596 | PASS | PASS | Rzeczywista algebra Banacha, poprawiono zdanie wprowadzające i osobno przypadek j=0 |

Po korekcie ponownie odczytano wyłącznie dotknięte fragmenty (stwierdzenie o jednoznaczności, indukcja dla krzywej i przykład algebry Banacha). Sekwencje label/ref/atlasref, begin/end, bloki TikZ i listingów zachowane przy ostatniej korekcie. 20 różnych lokalnych celów ref istnieje w aktualnych źródłach AM2-16–18; RTPC-18::thm:taylor15 istnieje i dotyczy wzoru całkowego przy zgodnych hipotezach. Bloby celów AM2-16 8616b2a5f08b3069255c4002af7d06c8ef7041bf, AM2-17 57db09b58576d719c63f6906b9207b0adab727d1, RTPC-18 44acc2d775ceb867b197cd140b1cb2be25278cc7. Nie jest to produkcyjny resolver. Zależności AM2-17 mogą wymagać kontroli wpływu po kolejnych korektach.

## Dwa pozostałe zgłoszenia R3+S3

- AM2-17, diagnostyczne 1008–1018: odczyt aktualnych wierszy 996–1004 i następującego wniosku; R3/S3 lokalnie PASS. Warunek istnienia wszystkich wymaganych iterowanych pochodnych, kolejność od prawej do lewej, indeksy i przypadek zerowego wielowskaźnika jawne. Blob 57db09b58576d719c63f6906b9207b0adab727d1.
- AM2-19, diagnostyczne 2113–2123: odczyt aktualnych wierszy 2050–2090; R3/S3 lokalnie PASS. Zakres 1≤p<∞ i p=∞ osobno, ciało skalarów, przedział oraz λ_1 jawne; norma ℓ^p nie jest przypisywana p<1. Blob 9cf47d748b525f018f49a3a41176eee3c6bae5df.

## Stan

Lokalnie potwierdzono 22/197 zgłoszeń tej partii (17: 1/39; 18: 20/20; 19: 1/92; 20: 0/46). Pozostało 175 zgłoszeń, w tym 38+91+46. Łącznie 367/1377 lokalnie potwierdzonych, 542/1377 objętych naprawami, diagnostyka 40/40. CI/PDF pozostaje 16/40 na wcześniejszych wejściach. Rejestry M/E niezmienione; aktualizacja po zakończeniu rewalidacji partii. Brak nowego formalnego PASS. Nie zlecono znacznika CI dla nieukończonej partii; nie rozpoczęto napraw AM2-21–24. Następnie pozostałe 38 zakresów AM2-17, 91 AM2-19 i 46 AM2-20, z kontrolą wpływu na AM2-18, bez powtarzania odebranych zakresów; następnie rejestry, CI/PDF i naprawy 21–24. Scalenie DG dopiero przy 38–40.
