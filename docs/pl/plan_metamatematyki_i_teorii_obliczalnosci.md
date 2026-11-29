# Metamatematyka i teoria obliczalności (MMT)

## Materiał przeniesiony bez zmian
1. MMT-16: algorytmy obliczalnosc i nierozstrzygalnosc.
2. MMT-17: arytmetyka formalna i kodowanie skladni.
3. MMT-18: reprezentowalnosc i diagonalizacja.
4. MMT-19: pierwsze twierdzenie godla o niezupelnosci.
5. MMT-20: prawda arytmetyczna i twierdzenie tarskiego.
6. MMT-21: operacje na dowodach i warunki wyprowadzalnosci.
7. MMT-22: drugie twierdzenie godla i twierdzenie loba.

## Dalszy rozwój po stabilizacji LST
Audyt pokrycia: modele obliczeń i równoważność modeli, funkcje rekurencyjne, redukcje, twierdzenia Rice'a i Kleene'ego, hierarchia arytmetyczna, stopnie Turinga, teoria dowodu (rachunki sekwentów, eliminacja cięcia, normalizacja), arytmetyka formalna i metamatematyka. Nie zakładać braków bez porównania istniejących źródeł. Dedukcja naturalna, składnia i pełność pierwszego rzędu pozostają w MOD; podstawy rachunku zdań w LST; logiki nieklasyczne w NCL. Zachować wszystkie etykiety i unikać dublowania dowodów.

## Zatwierdzony zakres podstawowy (28.11.2026)
Priorytet: pełne pokrycie poniższych bloków z dowodami, w pełni rozwiązanymi przykładami i audytami stabilizacyjnymi. Bez ćwiczeń lub zadań pozostawionych czytelnikowi do samodzielnego rozwiązania; istniejące ćwiczenia zamieniać na rozwiązane przykłady, zachowując ewentualne etykiety. Tematy średnie i opcjonalne odłożone.

1. MMT-23: równoważność maszyn Turinga, programów rejestrowych i funkcji częściowo rekurencyjnych; redukcje wiele do jednego i Turinga, zupełność problemu stopu, twierdzenie Rice'a (dodano; drugi audyt stabilizacyjny: konwencja wyjścia maszyny Turinga, odczyt wyniku i numeracja programów; audyt kontrolny źródeł bez nowych usterek; kompilacja PDF i CI niezweryfikowane).
2. MMT-24 (audyt stabilizacyjny 01: bezpośredni dowód normalizacji w porządku normalnym, lemat wyboru gałęzi i ścisłe zachowanie rozbieżności; audyt kontrolny źródeł bez nowych usterek; pełna standaryzacja poza zakresem tego dowodu; kompilacja PDF i CI niezweryfikowane): rachunek lambda: podstawienia, redukcje, twierdzenie Churcha--Rossera, kodowanie liczb i równoważność obliczeniowa.
3. MMT-25 (audyt stabilizacyjny 01 i audyt kontrolny źródeł bez nowych usterek; kompilacja PDF i CI niezweryfikowane): postać normalna Kleene'ego, twierdzenie s-m-n, twierdzenie Kleene'ego o rekursji, wersja z parametrami, zastosowania.
4. MMT-26 (audyt stabilizacyjny 01: rozróżnienie poziomu zerowego i formuł ograniczonych, domkniętość na kwantyfikatory ograniczone, macierze p.r.; audyt 02: doprecyzowano składnię kodów formuł ograniczonych i odsyłacze w przykładzie; audyt kontrolny źródeł bez nowych usterek; kompilacja PDF i CI niezweryfikowane): hierarchia arytmetyczna, uniwersalność, ścisłość, zupełność i klasyfikacje problemów; rozdział po MMT-18 ze względu na kodowanie arytmetyczne śladu. MMT-27 (audyt stabilizacyjny 01: wynikanie ze skończonych przesłanek i formuły otwarte, jawna sygnatura relacyjna, przykład przekładu i odsyłacz do drugiego twierdzenia Gödla; audyt kontrolny źródeł bez nowych usterek; kompilacja PDF i CI niezweryfikowane): twierdzenie Churcha, redukcja przez skończoną arytmetykę Robinsona, zupełność problemów decyzyjnych i wersja relacyjna; umieszczono po MMT-26 przed MMT-19.
5. MMT-28 (audyt stabilizacyjny 01: konwersja alfa, indukcyjny dowód podstawienia, pełność LK dla dowolnych sekwentów, lemat usuwania sprzeczności z następnika bez cięcia, uściślenie przekładu ND; audyt kontrolny źródeł bez nowych usterek; kompilacja PDF i CI niezweryfikowane): rachunki LK i LJ, konteksty multizbiorowe, rozdzielane konteksty w regułach dwuprzesłankowych, reguły strukturalne, poprawność LK, przekład ND i lematy pomocnicze. LJ z dokładnie jednym następnikiem; bez wbudowanej równości. MMT-29 (audyt stabilizacyjny 01: ścisłe śledzenie kontekstów i oznaczeń, przykład cięcia głównego z bocznym wystąpieniem, rozstrzygalność fragmentu zdaniowego przez skończony iloraz sekwentów, uściślenie efektywności; audyt kontrolny źródeł bez nowych usterek; kompilacja PDF i CI niezweryfikowane): lemat uogólnionego cięcia ze wskazanymi wystąpieniami, eliminacja cięcia LK i LJ przez indukcję leksykograficzną, własność podformuły z instancjami, niesprzeczność czystych rachunków, własność alternatywy i świadka LJ, przykłady redukcji.
6. Normalizacja dedukcji naturalnej i korespondencja Curry'ego--Howarda; cross-check MOD i NCL, bez powtarzania podstaw.

MMT-23 jest umieszczony po MMT-17 (zależność od kodowania i programów rejestrowych), przed reprezentowalnością. Zachowujemy dotychczasowe etykiety; numeracja plików jest identyfikatorem, nie kolejnością druku. Po ukończeniu materiału: audyt integralności i kompilacja PDF.
