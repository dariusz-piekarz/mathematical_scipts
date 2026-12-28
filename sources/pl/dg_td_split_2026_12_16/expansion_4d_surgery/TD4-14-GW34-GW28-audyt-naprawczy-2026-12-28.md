# Etap 77 — TD4-14: audyt naprawczy (28.12.2026)

Odczyt `4d8b316a45138be2dac982515f3dfd9f1e893350`, baza zapisu `394a30b8e5aac8096cfc3b04bd1c135c875b92f0`. Równoległe zmiany RGA-12 nie dotyczą sprawdzanych wejść. Zakres całego kandydata TD4-14, blob wejściowy `5b87df7a1f13e02b0d8e03b4d3a49ae8543a9dfa`, wyjściowy `b6477ea8ae74637500b74f836a3ba0a1ee15a3ea` (1124 wierszy). Nie powtarzano dowodów w rozdziałach macierzystych; sprawdzono ich kontrakty. Właściciel: kontynuacja DG/TD.

## Pokrycie odczytu naprawczego

| Zakres wejściowych wierszy | Rozstrzygnięcie |
|---|---|
| 1–204, graf, homologia brzegu, splecenie, przykład i metabolizer | Jawne znaczenie wag i macierzy, spójność i skończoność drzewa, typ formy, orientacja, przypadek p=2, identyfikacja brzegu kuli. Zachowano dowód alternatywnej kolumny odwrotności. |
| 205–511, obie wymiany, bilans wymierny i całkowity, indeksy krat | Ustalono dane sklejenia, rozmaitości i orientacje, H_1/H_2, pełny zakres argumentu Mayera–Vietorisa i zachowanie pairingów. Indeksy p² i p oraz wyznacznik p² pozostają bez zmiany. Dla chirurgii wzdłuż węzła: ramowanie, zorientowany węzeł i standardowa identyfikacja. |
| 513–648, grupa fundamentalna, Freedman, Park i K3 | Punkt bazowy, kołnierze, koprodukt bez wymogu iniektywności; zdefiniowano R, A, Y_7 i inkluzję. Jawne typy form i zgodność KS. |
| 650–877, reżimy SW i zasada rozróżniania z GW-28, Park, K3, splot współczynników | Orientacja homologiczna, wymiar oczekiwany, przestrzeń danych i komory. Wystarczający warunek rozróżniania przez wszystkie zgodne izomorfizmy H² i bijekcje struktur oraz wspólny znak, uwaga o 2-torsji. Dla Parka ustalona składowa stożka, oszacowanie małej perturbacji, znak funkcji ściany, dokładna wersja Taubesa–Li–Liu i sprzeczność PSC. K3: regularne włókno w otoczeniu cusp, identyfikacja grupowa, typ wykładników. |
| 879–969, tabela hipotez, trzy ilustracje w rozdziale i granice | Uzupełniono hipotezy twierdzeń w tabeli, zwłaszcza orientację homologiczną i komorę przy b₂⁺=1; doprecyzowano zgodność wielomianów Alexandera i zakres wniosków. Rysunki zachowano bez zmian, uzupełniono tekstowy kontekst. |

46 lokalnych grup napraw: `01-kontekst`, `02-graf`, `03-hipotezy-brzeg`, `04-sfera`, `05-splecenie-typ`, `06-C7-porzadek`, `07-Cp-blok`, `08-minory`, `09-metabolizer`, `10-metabolizer-warunek`, `11-C7-numer`, `12-wymiany-dane`, `13-kontrakcja`, `14-niezmienniki`, `15-rozklad`, `16-kołnierze`, `17-H1-warunek`, `18-indeks`, `19-indeks-ortogonalnosc`, `20-knot-wybor`, `21-knot-pushout`, `22-knot-pi1`, `23-Park-def`, `24-Park-homeo`, `25-K3-forma`, `26-K3-homeo`, `27-SW-dane`, `28-komory`, `29-SW-bijection`, `30-SW-functoriality`, `31-Cpq`, `32-Park-komora`, `33-K3-wlokno`, `34-SW-polynomial`, `35-SW-convolution`, `36-tablica`, `37-taubes`, `38-rysunek-legend`, `39-limits`, `40-SW-kryterium-algebraiczne`, `41-SW-kryterium-usuniecie-redundancji`, `42-K3-cusp`, `43-Q-typ`, `44-homologia`, `45-moduli`, `46-SW-pierscien-kontekst`. Nie dodano nowych przykładów ani nie poszerzono planu.

## Kontrole rachunkowe i statyczne

- Dowód indeksów: H₂(Y)=0, surjekcja H₁(Y)→H₁(B_p), z H₁(A)=0 wynikają H₁(X)=H₁(X_(p))=0; przez dualność i UCT H₂ obu zamkniętych rozmaitości jest wolna. Dwa ciągi MV dają indeksy p² i p, wymuszając H₂(B_p)=0. Dla macierzy S drugiej inkluzji |det Q_A|=|det S|²=p². Pierwsza ortogonalna podsuma ma wyznacznik modułu p⁴, zgodny z kwadratem indeksu. Nie wymaga to założenia prostej spójności A.
- Dokładna kontrola całkowita BigInt dla p=2,…,40: rekurencja minorów, tożsamość Qv=-p²e₀ oraz warunek dopełnienia ortogonalnego metabolizera, 39/39 bez rozbieżności.
- Dla n=1,…,40 dokładna kontrola współczynników iloczynu (z+1) z wielomianem naprzemiennym (po przesunięciu potęg); 40/40 bez rozbieżności. Park: χ=10, σ=-6, b₂=8, b₂⁺=1, b₂⁻=7, d=0. Kontrole te dokumentują rachunki, nie zastępują dowodów ani pełnego E3.
- 21/21 etykiet w tej samej kolejności, 10/10 lokalnych oraz 59/59 kwalifikowanych wystąpień (48 celów, każdy unikatowy w rzeczywistym pliku właściciela), środowiska zbilansowane, wszystkie trzy bloki TikZ identyczne tekstowo. Brak nowej kompilacji, nie sprawdzano wyglądu stron i nie uruchomiono produkcyjnego resolvera.
- Migracja nadal 10/16 źródeł, 188/254 etykiet, 20/27 TikZ. Formalne E3, DG-01, S3/R3 i odbiór techniczny pozostają otwarte; dotychczasowe dowody historyczne bez zmian. GW-34 miał E0 i DG-01 pending, nie nadano formalnego awansu.

## Przypięte źródła

- GW-34: `d7d003795af81eaeff4d95f5bda23844cb64b263`
- R36: `50020b7831c790ed449d2c007e639a1dc23206f6`
- TD4-09: `a7183f14aaf435700d835aa52e72806ca9bb0ac8`
- TD4-10: `0e1f04245adae361606ef9a4cb028b642ec8a955`
- TD4-12: `5eda9c6ff80081c57ac907264b216a9b190476b9`
- DG4-11: `fbd2742de33841ac703856b5eab97f4465720710`
- DG4-14: `15e5ea524fb54c51765570bda299bcc19b9811a7`
- DG4-12: `2c460653343602ab1287e62eb582710e33b584d1`
- DG4-10: `4b6756d32bb6b300509fe003c2114d4735427bd9`
- DG4-13: `9f92ba7b3fc161502f76144b6429385f0f022bd5`
- DG4-09: `214853db7ec8f96df7630b11f3c8b6579ab46023`
- DG4-04: `aa6461568d24db81be71dd4a7bf3df2450680914`
- TGRF-16: `f6e1e7b7e80907c011abcd62cc1772bf16de8ca2`

Następnie: audyt naprawczy delty i brakującego pokrycia GW-28–30 w DG4 (oraz TD4-02 i delty odsyłaczy DG4-13); wspólny E3/DG-01 według kolejności zależności. Bez powtarzania odebranych zakresów TD4-09/10/12.
