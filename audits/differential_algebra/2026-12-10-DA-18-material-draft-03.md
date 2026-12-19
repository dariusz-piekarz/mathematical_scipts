# DA-18 — szkic 03: eliminacja kwantyfikatorów (10.12.2026)

DA-owner, podstawa integracyjna de155c972ffbafaffc61ee5e5f9b556add9b478e. Szkic poza książką. AGENTS.md i celowane standardy, plan, inwentarz oraz rejestry odczytane; poprzedni blob 1298ed94a5bb2e9c9a502ea7c4bf88f534dea49c, nowy 2f3dcc4e9693e844a7ed8e514b71421c35a33503. Zachowano wcześniejsze ustalenia, nie ponawiano odbiorów DA-01–17.

## Zakres
1. Lemat przenoszenia skończonych warunków jednej zmiennej: przypadek elementu różniczkowo przestępnego oraz minimalnej rangi wielomianu zerującego się; różnowartościowość ewaluacji na pierścieniu niższych pochodnych, nierozkładalność nad ciałem ułamków, niezerowość współczynnika wiodącego i separantu. Redukcja z DA-10, zerowe reszty równań, niezerowe reszty nierówności, tożsamość Bézouta i pojedyncze zastosowanie Bluma do wielomianu niższego rzędu. Uwzględniono rząd zero i puste listy.
2. QE: zgodność typów bez kwantyfikatorów, izomorfizm generowanych pierścieni i ciał ułamków, skończona realizowalność przeniesionego typu, realizacja w rozszerzeniu elementarnym, kryterium przedłużania zgodnych krotek. Obejmuje pustą krotkę i negacje.
3. Zupełność modelowa i zupełność teorii (wspólne podciało Q z derywacją zerową).
4. Implikacja odwrotna Bluma przez rozszerzenie do modelu DCF₀ i elementarność inkluzji. Bez użycia tezy w dowodzie istnienia lub QE.

## Zależności i kontrola
DA-10 e4c376aaec2144df516310bf939f1e5b5745a743: odczytano definicję rangi, redukcję, dokładną postać algorytmu redukcji. MOD źródła: 32 ccc78d9e071d24ce2eca99562dec4698e6fa1b1f (def:mod-qe, def:mod-qe-qftype, thm:mod-qe-forth, cor:mod-qe-consequences), 30 c22eeb15c74c20ec1d1c14b7faa17b64c567d10c (thm:mod-type-elementary-extension), 33 9fb1ec86b4a2c87986fbb2b6170b7518ff9b1dc2 (kontekst zupełności modelowej). Sprawdzono rzeczywiste sformułowania i hipotezy. MOD w inwentarzu nieodebrany; brak formalnego odbioru zależności nie jest uznawany za PASS. Zastosowano atlasref z etykietami i lokalnym fallbackiem jak DA-17; pełny resolver, kwalifikacja aliasów i kompilacja otwarte. Porównano tw. 1.1 i wniosek 1.2 Markera, Model Theory of Differential Fields, MSRI 39 (2000), s. 55 (tekst i obraz strony): https://library.slmath.org/books/Book39/files/dcf.pdf. Dowód szczegółowy oparty na DA-10 i MOD, nie na cytowaniu samego wyniku Markera.

921 wierszy, 15 różnych etykiet, 11 dowodów, wszystkie 11 wcześniejszych etykiet zachowane. Kontrola stosu środowisk i lokalnej unikatowości etykiet bez usterek. R3/S3 uwzględniono przy pisaniu, formalne jednostkowe odczyty dopiero po ukończeniu materiału. Pełny skan archiwów, resolver, CI/PDF i odbiory pozostają otwarte. Bez nowych przykładów, aktywacji, zmian wspólnych rejestrów i formalnych statusów.

## Następnie
Sekcja 5: domknięcie różniczkowe — istnienie i jednoznaczność z dokładnością do izomorfizmu nad bazą; sprawdzić omega-stabilność, twierdzenia o modelach pierwszych oraz potrzebne hipotezy. Potem sekcja 6 i audyt naprawczy, stabilizacja 2+1, DK-01, E3/DG-01 oraz integracja i technika.

Pierwotna próba fast-forward nie powiodła się przy równoległym przesunięciu ITER6; potwierdzono niezmienione bloby źródła i planu i odtworzono drzewo na nowym HEAD, bez force.
