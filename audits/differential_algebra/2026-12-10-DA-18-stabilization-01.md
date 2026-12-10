# DA-18 — pierwsza czysta stabilizacja sekcji 1–4

Data 10.12.2026. DA-owner, odczyt na `18207ee7b78a07843a2372752e6bee169702949f`, źródło `6e124365dc4f0917d23cbe658505fd36fd2f3c58`. Zgodne z raportem naprawczym. Zakres wierszy 1–969; bez zmian TeX. Odrębny od poprzedniego odczytu naprawczego.

| Jednostka i zakres | R3 | S3 | Szczegółowość i wynik odczytu |
|---|---|---|---|
| Kontekst, domknięcie 1–49 | PASS | PASS | Jedna derywacja, char. 0, m≥1; s,t≥0 i puste rodziny. Ewaluacja zgodna z DA-02; przypadek rodziny jednoelementowej DA-16. |
| Równania 51–80 | PASS | PASS | Oba kierunki; Q=1 dla t=0; zmienna z i równanie zQ=1; świadek istnieje, ponieważ iloczyn w ciele jest niezerowy. |
| Język DF₀ 82–92 | PASS | PASS | Arności, inkluzje modeli, zachowanie działań i derywacji. |
| Interpretacja modelowa 94–169 | PASS | PASS | Zastępowanie tylko wolnych wystąpień nazwami wartości nie przechwytuje zmiennych; m=0 rozliczony przez zachowanie termów i spójników, m≥1 przez DA-02, indukcję po termach, prawdziwą koniunkcję DNF i przeniesienie świadków. Powrót do pierwotnego wartościowania. |
| Rząd i warunek Bluma 171–196 | PASS | PASS | Stałe niezerowe mają rząd −1, zerowemu nie przypisuje się rzędu. W warunku P jest niestały; kontekst K określony. |
| Rozwiązanie warunku Bluma 197–339 | PASS | PASS | n=0: algebraiczny pierwiastek i przedłużenie derywacji w char. 0. n≥1: algebraicznie niezależne t_i, F(T) dodatniego stopnia, nierozkładalny m i m′(α)≠0. Derywacja względna d:A→L, niezależność reprezentacji ilorazu, obie reguły rozpisane; e zeruje (m), zatem przechodzi na ciało ilorazowe; D_L^n t₀=α. Q zależy tylko od niższych formalnych pochodnych. |
| Domknięcie ⇒ Blum 341–353 | PASS | PASS | Lemat zapewnia rozszerzenie; zastosowano definicję dla jednej zmiennej, jednego równania i nierówności. |
| Schemat 356–407 | PASS | PASS | Skończone rodziny indeksowane przez M(k,h), k=0, d≥1; niezerowe współczynniki rzeczywistego rzędu, kwantyfikacja po całej rodzinie, x związana. |
| Równoważność schematu 409–453 | PASS | PASS | Wartościowanie współczynników i niezależność formalnych jednomianów; odwrotnie wybór stopni i uzupełnienie zerami; dla n=0 Q stałe, e może być 0. |
| Istnienie rozszerzenia 465–603 | PASS | PASS | κ nieskończona, układów ≤κ, Fξ⊆U w każdym kroku. W kroku następnikowym podciało generowane wszystkimi pochodnymi, kopia zachowująca Fξ punktowo; wolne miejsce w U, wybór ze zbioru struktur. Na granicy zgodne derywacje, |Fη|=κ. Po ω iteracjach skończony układ nad L ma współczynniki w jednym K_r. Nie użyto charakterystyki przez Blum ani QE. |
| Istnienie modelu 605–628 | PASS | PASS | Istnienie rozszerzenia, kierunek domknięcie⇒Blum i schemat; Q z derywacją zerową wystarczy do spełnialności. |
| Przenoszenie warunków 638–771 | PASS | PASS | W przypadku przestępnym iloczyn Q niezerowy (także t=0), wybór n>ord Q. W algebraicznym minimalna ranga, ewaluacja na B różnowartościowa, A nierozkładalny w Frac(B)[T], I,S niezerowe w a. Redukcja DA-10 daje R_H i mnożnik; R_P=0, R_Q≠0. Każdy czynnik S lub R_Q ma stopień <d (nie wymaga się tego od W). Bézout, niezerowy mianownik g, ord(Ig)<n; warunek Bluma i odtworzenie warunków, n=0 i puste listy uwzględnione. |
| Typ i QE 773–900 | PASS | PASS | Zgodne typy, pierścienie generowane przez termy, izomorfizm ciał ułamków. Puste krotki: Z i Q. Π dopuszcza zdania, przeniesienie parametrów przez σ, skończona realizowalność na mocy poprzedniego lematu; MOD-30 realizuje w rozszerzeniu elementarnym, negacja zapewnia równość typów. Kryterium MOD-32 stosowalne do spełnialnej teorii. |
| Zupełność 902–932 | PASS | PASS | QE daje elementarność zanurzeń; kanoniczne Q z zerową derywacją zapewnia zgodność zdań bez kwantyfikatorów. |
| Charakterystyka 934–968 | PASS | PASS | 1⇒2, 2⇔3, 3⇒1 przez modelowo zupełne K⊆M i świadka z E⊆M. Brak cyklu dowodowego z konstrukcją istnienia. |

Pierwszy czysty odczyt 11/11 dowodów i wskazanych jednostek tekstowych sekcji 1–4. Zero nowych defektów R3/S3; bez zmian źródła. Nie zalicza to jeszcze drugiego ani sceptycznego odczytu.

## Kontrole zależności i zachowanie sekcji 5–6

- DA-01 a2d6edf529f67907c62a601032665960209a21e6; DA-02 7b5a9bef7ad0ae3dda5a2fecd7638ca2c7b6b539; DA-10 e4c376aaec2144df516310bf939f1e5b5745a743; DA-16 4a40491faebc47186b8ad69a620aad921b41f0df; MOD-30 c22eeb15c74c20ec1d14b7faa17b64c567d10c; MOD-32 ccc78d9e071d24ce2eca99562dec4698e6fa1b1f.
- DA-11 cb3f47ddc352d97de914262e9361d6b1440f5e9f; DA-12 145a959374721b5f81ff33cd1ec6c51665337f76; MOD-34 e6dea11ff43bba99b3566176347ea705b33293a6; MOD-35 d4d01f029a2e1b117b10fb04b6ddc679a946c514. Wszystkie 10 blobów zgodne z raportami.
- Sekcje 5–6 wraz z końcem źródła identyczne z wersją e5a60244. Zachowano lokalne 2+1 czterech dowodów, bez ponawiania. Uzupełnienia w sekcjach 1–4 nie zmieniły twierdzeń używanych w sekcjach 5–6.
- 35 różnych celów ref/atlasref znalezionych jednoznacznie w 11 sprawdzonych źródłach (DA-18 i 10 zależności). Środowiska poprawnie zagnieżdżone, 20 etykiet, 15 dowodów. Kontrola celowana, nie produkcyjny resolver.
- Odczytano AGENTS, standardy, plan, katalog i aktualne rejestry M/E/kanoniczny oraz manifest. Nie zmieniano formalnych statusów ani rejestrów aktywnego DA-01–17. Pełne przeszukanie archiwów, niejawny graf, resolver, CI/PDF pozostają otwarte.

## Stan i następny krok

Pierwsza stabilizacja dowodów DA-18 15/15, druga 4/15, sceptyczny odbiór 4/15 (odziedziczony lokalny zakres 5–6). Pełne rundy 1/2. Następnie drugi odrębny czysty odczyt sekcji 1–4. Bez aktywacji i nowych przykładów.
