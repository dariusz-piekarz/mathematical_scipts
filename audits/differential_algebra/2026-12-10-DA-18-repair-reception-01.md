# DA-18 — odbiór napraw i odczyt naprawczy sekcji 1–4

Data 10.12.2026, DA-owner. Podstawa odczytu `ff2cca25bd31f0da96ed172a36d9d363a0ef3407`, blob `74009269eee7c54293ceadf020c5cd86d5b1fd21`. Nowy szkic `6e124365dc4f0917d23cbe658505fd36fd2f3c58` (6 sekcji, 20 etykiet, 15 dowodów, 1230 wierszy). Sekcje 5–6 identyczne bajtowo z poprzednim blobem, wcześniej porównane z lokalnym uzupełnieniem (259 wierszy treści). Zachowano ich udokumentowane lokalne 2+1; bez ponawiania.

## Odbiór pięciu grup napraw na wejściu

| Grupa | Zakres wierszy wejściowych | R3 | S3 | Uzasadnienie |
|---|---|---|---|---|
| 1. Interpretacja modelowa | 94–153 | PASS | defekt resztkowy | Poprawiona teza kwantyfikuje wartościowania; dowód wymaga jawnego zastąpienia wolnych wystąpień nazwami wartości i oddzielenia m=0 od indukcji dla pierścieni z DA-02 (m≥1). Naprawiono oba miejsca, bez zmiany tezy. |
| 2. Derywacja D_L | 220–225, 283–315 | PASS | PASS | D_L:L→L jest konstruowana, D na K przedłużana; d:A→L pośrednia, nie zakłada d(A)⊆A. |
| 3. Addytywność i Leibniz dla ilorazów | 228–281 | PASS | PASS | Suma: po rozwinięciu znikają wyrazy H(dV)GV i J(dG)GV z odpowiednimi wyrazami odejmowanymi; pozostają (dH G−H dG)V² i (dJ V−J dV)G². Iloczyn: licznik rozkłada się na JV(dH G−H dG)+HG(dJ V−J dV). G,V niezerowe w dziedzinie, wszystkie działania w L. Dobre określenie wynika z różniczkowania HG₁=H₁G. |
| 4. Nośnik U | 464–541 | PASS | PASS po doprecyzowaniu | U ustalone przed krokiem, F⊆U. Dla dowolnego nośnika Fξ mocy κ, |U|>κ gwarantuje miejsce na ≤κ nowych elementów. Kopia utrzymuje Fξ punktowo; na granicy suma pozostaje w U, moc κ. Dodatkowo wpisano jawnie inwariant Fξ⊆U oraz wybór kopii już w kroku następnikowym. |
| 5. Typ Π | 820–878 | PASS | PASS | Dopuszczone zdania bez y. Skończona alternatywna postać normalna nad F_a, przeniesienie σ i lemat jedn zmiennej dają realizację w M. MOD-30 realizuje typ częściowy w rozszerzeniu elementarnym, także formuły bez zmiennych wolnych. |

## Odczyt naprawczy pozostałej teorii (wejściowe zakresy)

| Jednostka | Wiersze | R3 | S3 | Sprawdzenie |
|---|---|---|---|---|
| Kontekst i definicja domknięcia | 6–49 | PASS | PASS | DA-01 jedna derywacja i char. 0; DA-02 m≥1 i ewaluacja, DA-16 specjalizacja rodziny jednej derywacji; s,t=0 jawne. |
| Wystarczają równania | 51–80 | PASS | PASS | Q=1 dla t=0, iloczyn niezerowy w ciele, zmienna z i zQ−1, oba kierunki. |
| Język DF₀ | 82–92 | PASS | PASS | Sygnatura, arności, inkluzje modeli są różniczkowymi rozszerzeniami. |
| Interpretacja modelowa | 94–153 | PASS | defekt naprawiony | Patrz grupa 1; ponowny czysty odczyt wymagany. |
| Rząd i warunek Bluma | 155–179 | PASS | PASS | Konwencja stałych niezerowych −1, zerowy bez rzędu, n≥0 przy nierówności. |
| Lemat o rozwiązaniu | 181–322 | PASS | PASS | n=0: DA-01 przedłużenie algebraiczne; n≥1: algebraiczna niezależność, czynnik m rozdzielczy, d i e, e(mJ)=0, D_L^n t₀=α, Q nie znika. |
| Domknięcie implikuje Blum | 324–336 | PASS | PASS | Jeden warunek równaniowy i nierównaniowy, lemat daje rozszerzenie. |
| Schemat | 339–390 | PASS | PASS | Skończone M(k,h), k=0, d≥1, e≥0, kwantyfikatory po współczynnikach, rozpoznanie rzeczywistego rzędu. |
| Równoważność schematu | 392–436 | PASS | PASS | Oba kierunki, unikatowość współczynników, Q stałe dla n=0. |
| Konstrukcja pozaskończona | 448–581 | PASS | PASS po doprecyzowaniu | Liczba układów ≤κ, wybór kopii, kroki graniczne i ω iteracji; współczynniki skończone w jednym K_r. Nie używa QE. |
| Istnienie modelu | 583–606 | PASS | PASS | Korzysta tylko z istnienia rozszerzenia i kierunku domknięcie⇒Blum. |
| Przenoszenie warunków | 616–749 | PASS | PASS | Przypadek bez zerujących się wielomianów i przypadek minimalnej rangi; I,S(a)≠0; nierozkładalność po usunięciu mianownika; DA-10 redukcja, Bézout nad ciałem ułamków, g i I niższego rzędu, przypadek n=0. |
| Typ i QE | 751–878 | PASS | PASS | Kryterium MOD-32 dla spełnialnej teorii, puste krotki, izomorfizm generowanych pierścieni i ciał, realizacja typu przez MOD-30, negacja zachowuje typ. |
| Zupełność | 880–910 | PASS | PASS | QE i wspólne podciało wymierne z zerową derywacją; zdania bez kwantyfikatorów. |
| Charakterystyka DCF₀ | 912–946 | PASS | PASS | Modelowo zupełne K⊆M i świadek w E⊆M; nie ma odwołania wstecz do tej charakterystyki w dowodzie istnienia. |

Pokryto wszystkie 11 dowodów sekcji 1–4 odczytem naprawczym. Nie zalicza się tego odczytu jako pierwszej czystej stabilizacji całej partii, ponieważ zawierał poprawki. Dwie zmienione jednostki: interpretacja modelowa i konstrukcja pozaskończona. Pozostałe drobne zmiany: komentarz wersji i podział długiej linii. Brak nowych przykładów.

## Zależności i technika

Odczytano aktualne DA-01 `a2d6edf529f67907c62a601032665960209a21e6`, DA-02 `7b5a9bef7ad0ae3dda5a2fecd7638ca2c7b6b539`, DA-10 `e4c376aaec2144df516310bf939f1e5b5745a743`, DA-16 `4a40491faebc47186b8ad69a620aad921b41f0df`, MOD-30 `c22eeb15c74c20ec1d1c14b7faa17b64c567d10c`, MOD-32 `ccc78d9e071d24ce2eca99562dec4698e6fa1b1f`. Etykiety aa:def:differential-field, aa:def:differential-extension i aa:tw:algebraic-derivation-extension są historycznymi etykietami DA-01. DA-11/12 i MOD-34/35 zgodne z raportem odbioru sekcji 5–6. Kontrola stosu środowisk, kolejności 20 etykiet, 15 dowodów i identyczności sekcji 5–6 PASS. Nie wykonano produkcyjnego resolvera, pełnego przeszukania archiwów, CI/PDF. Nie nadawano formalnych statusów.

Następnie pierwsza czysta stabilizacja sekcji 1–4 (11 dowodów, w tym dwie zmienione jednostki), potem druga i sceptyczny odbiór; bez ponawiania sekcji 5–6. DA-19 pozostaje w planie.
