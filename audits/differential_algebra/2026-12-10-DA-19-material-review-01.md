# DA-19 — przegląd materiałowy i plan 01

10.12.2026, DA-owner, rewizja odczytu `4b98b817fd995debcf6d3f89d294b5c747174114`. Plan użytkownika: ostatni rozdział, eliminacja różniczkowa i algorytm Rosenfelda–Gröbnera. Odczyt AGENTS, standardów, planu, inwentaryzacji i czterech rejestrów; 18 aktywnych rozdziałów, DA-18 formalnie odebrany. Drzewo rekurencyjne nieobcięte (7444 pliki), brak ścieżki szkicu DA-19. Odczytane 18 aktywnych źródeł DA, skan nagłówków, etykiet w kluczowych rozdziałach i terminów. Bez ponawiania dowodów. 

## Właściciele i zależności

| Wynik | Właściciel i dowód identyfikacji | Blob |
|---|---|---|
| Pierścień i ewaluacja | DA-02, da:def:differential-polynomial, da:thm:differential-polynomial-universal | 7b5a9bef7ad0ae3dda5a2fecd7638ca2c7b6b539 |
| Porządek, pseudodzielenie, redukcja, nasycenie | DA-10, da:def:differential-ranking, da:thm:pseudodivision, da:thm:differential-reduction, da:thm:prime-characteristic-saturation | e4c376aaec2144df516310bf939f1e5b5745a743 |
| Radykalne generowanie, rozszczepienie, skończona baza i rozkład | DA-11, da:def:radical-differential-generation, da:lem:radical-saturation-splitting, da:thm:ritt-raudenbusch, da:cor:radical-characteristic-decomposition | cb3f47ddc352d97de914262e9361d6b1440f5e9f |
| Zera i punkty generyczne | DA-12, da:thm:kolchin-universal-zeros | 145a959374721b5f81ff33cd1ec6c51665337f76 |
| Wiele komutujących derywacji, redukcja i Dickson | DA-14, da:def:partial-differential-field, da:lem:partial-dickson, da:def:partial-reduced, da:thm:partial-characteristic-existence | 7f1513a7f591a5a2e99f20a0dc3a1552f410f032 |
| Różniczkowe twierdzenie o zerach (jedna derywacja) | DA-18, da:thm:dcf-nullstellensatz | 1b5035f7b1f6b29353e3e35f8864f52f9f066760 |
| Nasycenie algebraiczne i lokalizacja | AA-12, aa:tw:localization-saturation, aa:tw:localization-radical | 4f9f42bcdb3a30bd310e38232a8977f7b9a58f7e |

DA-10 stosuje porządek zgodny z rzędem i jedną derywację; nie przenosić automatycznie dowodu zakończenia na porządek blokowy lub wiele derywacji. DA-11 jawnie ogranicza twierdzenie Ritta–Raudenbuscha do jednej derywacji, nie daje algorytmu. DA-14 zapowiada wprost pełną eliminację, rozkład i efektywną kontrolę zgodności jako DA-19. DA-18 dotyczy DCF0, nie wielu derywacji. W wersji częściowej używać rozszerzeń różniczkowych lub jawnie cytować odpowiedni wynik z pełnymi hipotezami. 

## Kontrola archiwów i innych właścicieli

Celowany skan sześciu źródeł: trzy szkice DA-10/11/14 oraz sources/pl/geometria_algebraiczna(1).tex, sources/pl/teoria modeli(1).tex, sources/pl/differential_geometry_and_topology/05-algebra-abstrakcyjna(2).tex. Brak Rosenfelda/Buchbergera w tym zakresie; monolit geometrii wspomina bazy Gröbnera, bez wykrytej konstrukcji. AA-11, ALG-01, ALG-04 odczytane: ALG-01 zapowiada bazy Gröbnera (wiersz 662), AA-11 brak trafień, ALG-04 wzmianki o eliminacji bez algorytmu Buchbergera. Katalog aktywny nie ma rozdziału zatytułowanego bazy Gröbnera/Buchberger. Nie oznacza to braku właściciela w pełnym repozytorium: pełne przeszukanie treści archiwów i innych skryptów pozostaje otwarte (ponowny odczyt drzewa nie powiódł się). Nie przejmować ogólnej teorii baz Gröbnera bez ustalenia właściciela; lokalnie potrzebny interfejs skończonego obliczenia nasycenia i testu przynależności, z jawnym źródłem dla cytowanego wyniku.

## Plan DA-19 (6 sekcji)

1. Układ skończonych równań F i nierówności H nad efektywnie zadanym ciałem różniczkowym char. 0; reprezentacja przez pierwiastnik ideału różniczkowego nasycony iloczynem H; operacje rozgałęzienia, puste rodziny, sprzeczność, odróżnienie zbiorów rozwiązań od domknięcia Kolchina. Porządek eliminacyjny i jego dobre uporządkowanie.
2. Redukcja dla wielu komutujących derywacji, wspólne pochodne wiodące, wielomiany par krytycznych, warunek koherencji. Uzasadnienie zakończenia redukcji przy rzeczywiście dopuszczonym porządku, bez fałszywego założenia skończonych zbiorów poprzedników.
3. Układy regularne: dokładne hipotezy wybranej wersji, algebraiczne nasycenie, niezerowe dzielniki, lemat Rosenfelda dla wielomianów częściowo zredukowanych oraz lemat Lazarda o radykalności. Rozróżnienie redukcji częściowej i pełnej; nie zakładać pierwszości nasycenia.
4. Algorytm Rosenfelda–Gröbnera: stan kolejki, rozgałęzienie osobliwe/regularne, testy zgodności i aktualizacja par krytycznych, dowód zachowania ideału i zakończenia. Jeżeli pełny dowód twierdzenia algorytmicznego nie jest odtworzony, jawnie oznaczyć cytowane twierdzenie i nie nazywać uproszczonego schematu implementacją.
5. Test przynależności do radykalnego ideału przez redukcję i skończone algebraiczne obliczenia, kontrakcja do podpierścienia wybranych niewiadomych przy porządku eliminacyjnym. Nie utożsamiać projekcji zbioru punktów z jej domknięciem. 
6. Zakres: regularna dekompozycja nie musi być pierwsza ani minimalna; przypadki pustego rozkładu i zerowego ideału, zależność od porządku, efektywny model współczynników i ograniczenia (bez nieuzgodnionych oszacowań złożoności).

Literatura zweryfikowana na poziomie opisów publikacji: F. Boulier, D. Lazard, F. Ollivier, M. Petitot, *Representation for the radical of a finitely generated differential ideal*, ISSAC 1995, DOI 10.1145/220346.220367; ciż, *Computing representations for radicals of finitely generated differential ideals*, DOI 10.1007/s00200-009-0091-7; F. Boulier, *Some improvements of a lemma of Rosenfeld*, CS-96-13, https://uwspace.uwaterloo.ca/items/9795a03f-779f-44ac-a426-9106fab7b4cd. Dokładne twierdzenia i wersję algorytmu sprawdzić w pełnym tekście przed pisaniem odpowiednich sekcji.

Bez nowych przykładów, źródła DA-19, aktywacji i zmian formalnych statusów. Następnie sekcja 1 z R3/S3. Brak checkoutu i pełnego grep archiwów jawny; produkcyjny resolver oraz globalny odbiór po DA-19 otwarte.
