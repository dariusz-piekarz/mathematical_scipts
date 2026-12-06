# AM2-01–03 — audyt przykładów E, pierwszy czysty przegląd

Data: 2026-11-30  
Zakres: wyłącznie szczegółowość i kompletność przykładów, kontrprzykładów oraz obliczeń pełniących ich funkcję, zgodnie z `docs/pl/AUDYT_PRZYKLADOW.md`. Nie jest to audyt dowodów twierdzeń ani pełny audyt rozdziałów.

## Zweryfikowane źródła

| Rozdział | Blob | Jawne przykłady sprawdzone |
|---|---|---:|
| AM2-01 — Przestrzenie unormowane i Banacha | `be60dab9dcee873b96a9b8927abfc8a216c0618a` | 2 |
| AM2-02 — Szeregi w przestrzeniach Banacha | `6dd441091f169d0a96ffa7237ef4f3e580a1b808` | 7 |
| AM2-03 — Zbieżność bezwzględna, warunkowa i bezwarunkowa | `60fd9ab5505de4acd282339162a7d667c006c661` | 3 |

## AM2-01

1. **Normy w przestrzeni współrzędnych.** Sprawdzono nieujemność, dodatnią określoność, jednorodność i nierówność trójkąta dla norm `l^1` i `l^infty`, a także obie nierówności równoważności. Konstrukcja normy euklidesowej w tekście bez osobnego środowiska przykładu również została odczytana: wskazano użycie Cauchy'ego–Schwarza i wyprowadzono nierówność trójkąta przez podniesienie do kwadratu.
2. **Niezupełna przestrzeń unormowana.** Zweryfikowano estymatę normy różnicy ciągu obcięć, warunek Cauchy'ego, granicę w `ell^infty`, nieskończony nośnik granicy oraz argument jednoznaczności wykluczający granicę w `c_{00}`.

Rysunki kul jednostkowych sprawdzono w zakresie zgodności podpisów i towarzyszącego im opisu matematycznego. Kod Plotly jest kodem do wizualizacji, nie odrębnym przykładem matematycznym.

**Wynik:** w dwóch przykładach nie stwierdzono braków wymagających poprawki w zakresie E. Nie stwierdzono dodatkowych przykładów w tekście ciągłym.

## AM2-02

Sprawdzono wszystkie siedem przykładów:
1. **Wyrazy dążące do zera nie wystarczają** — dolne oszacowanie normy bloku harmonicznego i zastosowanie kryterium Cauchy'ego.
2. **Zbieżność współrzędnościowa nie wystarcza** — wzór na sumy częściowe, zbieżność każdej współrzędnej i stała odległość między różnymi sumami częściowymi w `ell^2`.
3. **Grupowanie nie musi zachowywać rozbieżności** — dwa podciągi sum częściowych o różnych granicach oraz znikające bloki parzyste.
4. **Bloki o nieograniczonej długości** — pokrycie indeksów, zbieżność wyrazów do zera, sumy końcowe bloków, sumy w połowie bloków i wielkość maksymalnego przyrostu.
5. **Konieczność zupełności** — bezwzględna zbieżność szeregu w `c_{00}` i granica w `ell^infty`, która nie należy do `c_{00}`.
6. **Przypadek graniczny kryteriów** — ilorazy i pierwiastki dla `v/n` oraz `v/n^2`, z poprawnym rozróżnieniem wyników przy granicznej wartości 1.
7. **Kontrola błędu obcięcia** — suma ogona geometrycznego, przypadek `q=0` i rachunek dla `q=1/2, N=10`.

Dodatkowo odczytano objaśnienie do rysunku bloków: zaznaczone wartości sum częściowych odpowiadają końcom i środkom bloków. Uwaga rozróżniająca zbieżność zwykłą i bezwzględną od bezwarunkowej została sprawdzona jako kontekst odsyłający do przykładów, nie jako nowy przykład.

**Wynik:** wszystkie siedem przykładów ma określone dane, obiekt, rachunek i wniosek; nie stwierdzono potrzeby poprawki E. Dodatkowe wzmianki w tekście są odwołaniami lub interpretacją już sprawdzonych konstrukcji.

## AM2-03

Sprawdzono wszystkie trzy przykłady:
1. **Szereg harmoniczny naprzemienny** — kryterium Leibniza, rozbieżność szeregu modułów, obliczenie (S_4=7/12), (S_5=47/60) i oszacowanie reszty po 100 wyrazach.
2. **Przestawienie szeregu harmonicznego naprzemiennego** — wyliczenie indeksów dodatnich i ujemnych, rozłączność i zupełność klas indeksów, rachunek różnicy sum częściowych, identyfikacja granicy (	frac32 S) oraz wykazanie, że różni się ona od (S). Sprawdzono również użycie wniosku o ograniczonej długości bloków.
3. **Bezwarunkowa, ale nie bezwzględna zbieżność w `ell^2`** — obliczenie norm skończonych sum po zbiorach, kontrolę ogona szeregu (sum n^{-2}), kryterium bezwarunkowej zbieżności i wskazanie sumy.

Dwie uwagi zawierające odwołania do przykładów oraz zdanie o tym, że przestawienia szeregu rzeczywistego pozostają na osi rzeczywistej, sprawdzono jako objaśnienia/konsekwencje, a nie osobne konstrukcje przykładowe.

**Wynik:** nie stwierdzono braków wymagających poprawki w zakresie E.

## Podsumowanie i dalsza procedura

- Przejrzano 12/12 jawnych przykładów w trzech rozdziałach, a także wykryte konstrukcje przykładowe w tekście ciągłym, podpisach i uwagach.
- Nie wprowadzano zmian w rozdziałach, więc ich bloby pozostały niezmienione.
- To pierwszy czysty przegląd (etap 1 z 2+1), a nie odbiór E3.
- Do E3 pozostają: drugi czysty audyt, niezależne potwierdzenie sceptyczne, pełne CI AM2 oraz kontrola finalnego PDF i rysunków.
- Następna iteracja ma wykonać drugi czysty audyt tych samych trzech rozdziałów na tych samych blobach. Nie wolno zaliczyć ponownie bieżącego odczytu ani nadać E3 przed zakończeniem procedury.

Brak zmian źródłowych oznacza, że nie ma potrzeby regenerowania etykiet ani zmiany identyfikatorów.
