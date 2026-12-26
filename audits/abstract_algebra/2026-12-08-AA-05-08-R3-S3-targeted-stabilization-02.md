# AA-05–08 — domknięcie T1, druga stabilizacja lokalna oraz sceptyczny odbiór przykładów

Właściciel AA-DK01-R3S3-2026-12-08. Przypięte wejście d3dfee11df90bd73cd15574df8667112a54f0684, plan 2521b0835bc76777534114a4e9cb01d9170f8113. Bloby zgodne z raportem aec7fa76a22fa9fc2d80edb3e0fb4cb65eb96370: AA-05 ed23e18a5b4947121cc7789d950df6199cb2bff1; AA-06 a007898e9e1234058c027042ba7590767a237257; AA-07 0cd25553173c56c8ebc26d614ae96007c3861c75; AA-08 8cb98453a2ffb2c2eaaf452d6c279272c2430e3c.

## Czysty odczyt ostatniej korekty

AA08-DK-P01, 211–236, z kontekstem 191–210: dodatnie indeksy są jawne w obu częściach lematu; klasy modulo 2 utożsamia się z reprezentantami 0 i 1. Dla dowolnego skończonego nośnika istnieje dodatnie całkowite n obejmujące ten nośnik, także dla nośnika pustego; przekątniowa funkcja jest określona na każdym indeksie I. PASS R3/S3. Domknięto lokalny odczyt pierwszej fazy 58/58 według uzgodnionej mapy. Nie jest to formalny DK-01.

## Druga faza — rzeczywisty ponowny odczyt uzgodnionych zakresów

Numeracja 05-01 itd. zgodnie z mapą aec7fa76. Wiersze AA-08 po przesunięciu +2 od 238; pozostałe niezmienione. R3/S3 PASS lokalnie dla poniższych zakresów; zależne historyczne dowody i rachunki zachowujemy w granicach udokumentowanego kontekstu. T2 oznacza drugi czysty odczyt naprawionego zakresu, nie pełne ponowne audytowanie wszystkich historycznych konstrukcji.

| Zakres T/P | Wiersze | Kontrola |
|---|---|---|
| 05-01,02 | 45–59;169–231 | r=0, skończoność, maksymalne normalne i multizbiory typów, bijekcja indeksów. |
| 05-04,05,06 | 424–438;565–573;632–673 | równoważność uwzględnia trywialne czynniki; rekurencja pochodna; trzy implikacje wraz z G trywialną. |
| 05-07,09,10 | 965–977;232–238;787–818 | poprawność rekurencji q_i; C_n dla n dodatniego; pięć różnych punktów i kontekst A_n. |
| 06-01 | 249–265 | i,p,s i grupy trywialne, właściwe typy i konwencja rozszerzenia. |
| 06-05,06 | 507–559;677–762 | automorfizmy dla q pierwszego, d=0 w ograniczeniu pierwiastków, przypadek q=2; rozkład Sylowa, osobny przypadek G trywialnej przed maksimum klas nilpotentności. |
| 06-07,08 | 371–379;772–809 | F_q dla q pierwszego, zapowiedź tensora z ograniczeniem do przypadku przemiennego (nie stwierdzenie wykluczające AA-18). |
| 07-01–07 | 82–94;105–117;163–210;234–248;349–378;445–467 | formalny alfabet, pusty stos, sklejanie, grupowość i własność uniwersalna; skończony nośnik w abelianizacji i etykietowanie czynników. |
| 07-08,09 | 790–827;1008–1019;1464–1488 | konkretna krawędź i kierunek przejścia, argument pierwszego skreślenia; podział kuli, typy ruchów i indeksów, złożenie bijekcji. Etapy pośrednie zachowują odbiór 21b9523/84b21b1, nie ponawiano pełnego historycznego dowodu każdego lematu. |
| 07-10–15 | 1038–1123 | działanie, rozkłady i ich składanie, etykiety, pusty zbiór, przesunięcie łańcucha. |
| 07-16–20 | 1253–1268;1285–1293;1317–1321;1339–1346;1447–1458 | iloczyn macierzy rzędu jeden z pustym iloczynem dla n=1, swoboda, wybór, przeniesienie rozkładu na orbity, globalne ruchy przy wchłonięciu środka. |
| 07-21–27 | 31–52;70–81;223–233;418–444;654–686;1074–1089;1222–1252 | typy strzałek w diagramie i kod źródłowy, rozłączne kopie, F_r i baza, zanurzenia czynników, drogi, etykiety i wektory. PDF i wykonawczy resolver poza zakresem. |
| 08-02–04 | 191–210;238–266 | iloczyn i suma dla I pustego, skończone generowanie r=0 i iloraz Z^r. |
| 08-06–08 | 340–404;492–506 | części p-pierwotne, skończone rozkłady i ich jednoznaczność, Prüfer jako podgrupa; warunki obowiązują dla każdej pierwszej p. |
| 08-10,11 | 601–651;653–719 | typy map i relacje, własność uniwersalna, naturalność przez dwuliniowość, m=1, B trywialna; gcd i Z⊗B. |
| AA08-DK-P01 | 211–236 | w drugim odczycie rozróżniono skończone I, przeliczalny nośnik i wszystkie funkcje; przeciwna współrzędna należy do zbioru reprezentantów, więc argument przekątniowy działa dla każdej hipotetycznej enumeracji. |

Druga stabilizacja lokalna 38/38 T i 11/11 P. Brak nowych korekt w sprawdzonych zakresach. 

## Sceptyczny odczyt przykładów (R3/S3)

| ID mapy | Wiersze | Wynik i kontrola |
|---|---|---|
| 05-03 | 344–354 | PASS: różnica między C4 i C2×C2 nie wynika z liczby elementów, lecz z rzędu elementów; czynniki C2 w obu. |
| 05-08 | 1034–1055 | PASS: komutator r² nie jest jedynką, centralny; iloraz abelowy, pochodna dokładnie <r²>, klasa 2. |
| 06-02 | 312–352 | PASS: n≥3 gwarantuje r≠r^{-1}, odróżnia symetrie od iloczynu prostego; dwie orientacje i kompletność listy. |
| 06-03 | 380–413 | PASS: K może mieć dwa elementy, nie wymaga się nieabelowości ogólnej grupy; parametr u≠0, odzyskanie parametrów z wartości 0 i 1, grupa rzędu 21 dotyczy konkretnego K=F7. |
| 06-04 | 449–496 | PASS: jądro centralne, iloraz C2×C2; przekrój wymagałby trzech inwolucji, jest tylko jedna. |
| 08-01 | 98–107 | PASS: 3[2]=0 w Z/6Z, skalar nieodwracalny; niezerowy skalar w ciele jest odwracalny. |
| 08-05 | 316–326 | PASS: rząd klasy 1/n wynosi n, dla n=1 jest to zero; skończony wykładnik nie istnieje. |
| 08-09 | 551–577 | PASS: niezerowe elementy bazy w Z[1/2] są liniowo zależne parami nad Z, hipotetyczna baza jednoelementowa nie generuje x/2. |
| 08-12 | 721–739 | PASS: tensor grup C2,C3 trywialny, C4,C6 daje C2; w zapowiedzi tensor nieprzemienny ma prawy i lewy moduł, nie gwarantuje kanonicznego działania R. |

E+1: 9/9 lokalnie, bez nowych korekt. Nie jest to formalne E3, nie uruchamiano ponownie historycznych testów rachunkowych.

## Dalszy zakres

Wszystkie 58 zakresów z mapy mają udokumentowany lokalny odbiór pierwszej fazy i odpowiednio drugi odczyt lub sceptyczny odczyt przykładów. Odrębny sceptyczny odbiór teorii i prozy (38 T + 11 P) pozostaje do wykonania. Pełne pokrycie konstrukcji w pozostałych dowodach, formalny DK-01 oraz odbiór techniczny pozostają otwarte. TeX niezmieniony; manifest i rejestry bez zmian, brak dodatkowego CI/PDF. 49/145 zgłoszeń pierwotnych z zastosowanymi poprawkami. Następny krok: sceptyczny odbiór teorii/prozy i uzgodnienie brakującego pokrycia DK-01 AA-05–08, bez powtarzania odebranych rachunków.
