# DA — globalny audyt spójności, partia 07 (10.12.2026)

DA-owner. Podstawa odczytu af580f9fdc549a4d1d08eb87d7f6c53ec33e908b; podstawa integracji 9c419a2755d32b076f3a98580d315921b2d7eb28. Porównanie podstaw wykazało wyłącznie równoległe zmiany poza odczytanym zakresem DA/AA i jego rejestrami. Odczyt AGENTS.md, standardów, planu, manifestu i rekordów M/E, kanonicznych oraz inwentaryzacji. Bez checkoutu wykonawczego i ponawiania odebranych dowodów.

| Rozdział | Aktualny blob | Jawne ref/eqref/cref/atlasref | Do wcześniejszych DA | Do AA |
|---|---|---:|---:|---:|
| DA-10 | cc59f31055e35cf73cfcc4753d106e784540a1e5 | 14 | 5 | 1 |
| DA-11 | cb3f47ddc352d97de914262e9361d6b1440f5e9f | 19 | 9 | 0 |
| DA-12 | 145a959374721b5f81ff33cd1ec6c51665337f76 | 19 | 10 | 0 |
| DA-13 | 9328e1e0d8067d558759f60bc1b310efb15f4dc8 | 21 | 15 | 0 |
| DA-14 | 582c2304bcf8d70dad3f10eec2190fd030b99969 | 14 | 5 | 0 |
| Razem | | 87 | 44 | 1 |

42 wystąpienia we własnych rozdziałach. Cele 87/87 zlokalizowane w aktywnych źródłach DA-01–14 i AA-12 prostym skanem etykiet, nie produkcyjnym resolverem. Bloby M/E 5/5 zgodne. Odczyt interfejsów, nie ponowny pełny DK-01.

## Odczyt semantyczny

- DA-10: własność uniwersalna DA-02 obejmuje pierścień różniczkowy, nie tylko ciało (ewaluacja w Q[t]); przy pseudodzieleniu pierścień współczynników jest dziedziną, a przy nasyceniu potęgi niezerowego H nie zawierają zera. AA-12: sformułowanie aa:tw:localization-saturation niezmienione. Kryterium pierwszości używa właściwego pierwszego ideału i zbioru charakterystycznego, nie dowolnego zbioru autoredukowanego. R3: bez potwierdzonego defektu interfejsu; S3: otwarta korekta wstępu.
- DA-11: charakterystyka 0 zapewnia Q-algebrę wymaganą przez da:thm:differential-radical. Porządek zgodny z rzędem jest tym ustalonym w DA-10. W dowodzie Ritta–Raudenbuscha ideał maksymalny bez skończonej bazy jest właściwy i pierwszy przed użyciem nasycenia; rozkład właściwego radykalnego ideału i minimalność zwykłych ideałów pierwszych rozróżnione. R3/S3: bez potwierdzonego defektu interfejsu.
- DA-12: ewaluacje są homomorfizmami różniczkowymi, Ritta–Raudenbuscha stosuje się do radykalnych ideałów w tym samym R; składowe rozpatruje się dla niepustych zbiorów domkniętych. Realizacja ideału pierwszego odbywa się w ciele ułamków różniczkowej dziedziny R/p. Nie zakłada się różniczkowego domknięcia K ani L. Zera we wszystkich rozszerzeniach nie są zerami w jednym dowolnym L. R3/S3: bez potwierdzonego defektu interfejsu.
- DA-13: jawnie rozróżnione K, L i E=K<a>; jądro ewaluacji jest właściwe pierwsze; porządek zgodny z rzędem gwarantuje obecność poprzedników w filtracji. Współczynniki wiodące i separanty nie znikają modulo p. Przykład punktu t z DA-12 zachowuje K=Q i Dt=1; rachunek nieponawiany. R3/S3: bez potwierdzonego defektu interfejsu.
- DA-14: kryterium zbioru charakterystycznego jest analogiczne, nie zastosowano twierdzenia o istnieniu dla jednej derywacji; odrębne istnienie z lematu Dicksona. Formalne definicje zmiennej wiodącej i separantu przenoszą się na wielowskaźniki przy nowym porządku. Lokalizacja osobno dla każdej derywacji, komutowanie sprawdzone na ciele ułamków. Specjalizacja s=1 daje wzór DA-13. R3: bez potwierdzonego defektu interfejsu; S3: otwarta korekta wstępu.

## Porównanie historycznych zależności

Odczytano 10 różnych historycznych blobów z map M/E, wszystkie różne od bieżących blobów właścicieli. Porównano fragmenty sformułowań pod używanymi etykietami. Zmiany doprecyzowują przede wszystkim typy, indeksy, generowanie, zakres i notację; bez potwierdzonej sprzeczności z przejrzanymi zastosowaniami. Nie oznacza to pełnego bajtowego porównania dowodów ani zamknięcia niejawnego grafu; historyczne dependency_blobs zachowane.

| Właściciel | Stare bloby (skróty) | Bieżący blob |
|---|---|---|
| DA-01 | 88b3234, dfeac4c | a2d6edf529f67907c62a601032665960209a21e6 |
| DA-02 | 70b4f90, d6e54d2 | 7b5a9bef7ad0ae3dda5a2fecd7638ca2c7b6b539 |
| DA-10 | 229900d, 8dd3d9a | cc59f31055e35cf73cfcc4753d106e784540a1e5 |
| DA-11 | 600e0f7 | cb3f47ddc352d97de914262e9361d6b1440f5e9f |
| DA-12 | e406b57 | 145a959374721b5f81ff33cd1ec6c51665337f76 |
| DA-13 | 2b960ff | 9328e1e0d8067d558759f60bc1b310efb15f4dc8 |
| AA-12 | 3b434de | 4f9f42bcdb3a30bd310e38232a8977f7b9a58f7e |

## Kolejka lokalnych doprecyzowań

1. DA-10, wiersze 8–10: ogólna zapowiedź zastąpienia badania wszystkich pochodnych równań skończonym rachunkiem nie wskazuje warunków redukcji. S3 defekt precyzji zakresu, R3 brak potwierdzonego błędu twierdzenia. Doprecyzować: dla ustalonego skończonego zbioru autoredukowanego i danego wielomianu skończona redukcja z mnożnikami; efektywność pod warunkami da:thm:differential-reduction. Nie obiecywać skończonego generowania dowolnego ideału różniczkowego.
2. DA-14, wiersze 5–7: „wzrost liczby niezależnych pochodnych” nie nazywa mierzonej wielkości ani skończonego układu generatorów. S3 defekt, R3 brak potwierdzonego błędu twierdzenia. Zapowiedź odnieść do stopnia przestępności ciała generowanego przez pochodne ustalonego skończonego układu do rzędu r nad K, zgodnie z da:thm:kolchin-ordinary-dimension-polynomial.

Następnie dwie lokalne poprawki wstępów, jednorazowa rewalidacja R3/S3 wg AGENTS §5.1, uzgodnienie manifestu i rejestrów na nowych blobach, a później DA-15–17. Bez zmian TeX, nowych przykładów, powtarzania odebranych dowodów, zmiany statusów i CI w tej partii. Pełny grep archiwów, produkcyjny resolver, niejawny graf i końcowy CI/PDF otwarte.

Globalnie: 14/17 rozdziałów objętych diagnostyką interfejsów (9+5), 135 wystąpień odsyłaczy do wcześniejszych DA (91+44), dodatkowo jeden do AA w tej partii. Sześć wcześniejszych napraw rozliczonych, dwie nowe otwarte. Liczniki dotyczą kampanii, nie nowego pełnego E3/DG-01/DK-01.
