# AZ1-45 — przygotowanie, partia 3 (21.12.2026)

Baza `d2c311996de9c660f191797fad28f94f1f089667`, rodzic `f990c874f53dd66cfab30e4acf4a005a67f0033f`. Równoległe 11 commitów (DG, RP, TS, HA-20, OP-10, czytnik) zachowane. Brak zmian w szkicu, planie AZ I, 11 źródłach właścicielskich i ich wpisach DG-01/E3 (porównanie wpisów obu rejestrów).

Szkic `drafts/pl/complex_analysis_i/45-interpolacja-holomorficzna.tex`: `bf31cab9aecf763b05dee4d2865be21c09615ffe` → `53f75984cbddbb4a9d2b2d3255d813f9496ec531`. Wprowadzenie i §1–3 zachowane, z wyjątkiem komentarza pierwszego wiersza.

## Sekcja 4

- Macierz Picka dla znormalizowanych danych pochodnych: współczynniki rozwinięcia jądra, niezależność od wyższych współczynników i hermitowskość.
- Redukcja Schura w węźle wielokrotnym: zredukowane krotności, odwracalność obciętych mnożeń, kongruencja z blokiem diag(1,P'), spadek rzędu o jeden; przypadek wartości brzegowej osobno. Dowód równoważności warunków interpolacyjnych przez podzielność lokalną.
- Kryterium Nevanlinny–Picka dla krotności, indukcja względem liczby wszystkich warunków; pełna parametryzacja i stopień jedynego interpolantu przy osobliwej macierzy.
- Kryterium Carathéodory'ego–Fejéra: P = I − TT*, T dolnotrójkątna macierz Toeplitza. Kontrakcja, ścisła kontrakcja, przypadek osobliwy.
- Minimalna norma równa normie operatorowej T; jednoznaczność minimum (także dla T=0).
- Przykład dwóch współczynników, jawne dopełnienie Schura, trzy różne przypadki i parametryzacja.

## Kontrola przygotowawcza

§4: pięć jednostek definicyjno-twierdzeniowych, jeden przykład i cztery dowody. Całość §1–4: 18 jednostek (w tym 1 przykład), 13 dowodów, 1426 wierszy. 23 etykiety, 23/23 kwalifikowane odsyłacze (19 celów) oraz 28/28 lokalne; resolver lokalny na 51 dokumentach porównawczych PASS. Skaner kontekstowy: 0 kandydatów, self-test PASS. Zagnieżdżenie środowisk i terminologia PASS. Właściciele jak w partii 2; brak nowych celów zewnętrznych. To kontrola przygotowawcza, nie formalny audyt.

**Następnie:** §5, macierzowa wersja interpolacji Picka i rozliczenie OP-25/27. Po ukończeniu całego szkicu jeden audyt naprawczy, jeden E3/DG-01 i jeden R3/S3. Nie aktywowano rozdziału, nie uruchamiano CI/PDF, nie zmieniano rejestrów; 48/50 aktywnych.
