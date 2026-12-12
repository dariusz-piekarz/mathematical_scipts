# DA-18 — lokalna stabilizacja 2/2 i sceptyczny odbiór sekcji 5–6

Data: 10.12.2026. Materiał lokalny przeznaczony do przekazania DA-owner; nie jest formalnym odbiorem rozdziału.

## Identyfikacja wejścia

- `DA-18-uzupelnienie-stabilizacja-2.tex`: 284 wiersze, SHA-256 `0aee2785f5c7155602b04ade404deaeefcfcdc95468e52823676cc78bf294c0b` — rzeczywisty skrót pliku zgodny z raportem pierwszego lokalnego odczytu. Nie zmieniano źródła.
- Podstawa ITER6: DA-18 `2f3dcc4e9693e844a7ed8e514b71421c35a33503`, plan `3a183ea04b3a1f7a6d9d8f4a7b74726f4d0dc264`, AGENTS `601eb2ded9c7e0ab844e288344be7981eaf09d8a` — ponownie pobrane, zgodne. Nadal cztery zapisane sekcje, przydział DA-owner.
- Ponownie pobrano i porównano DA-11 `cb3f47ddc352d97de914262e9361d6b1440f5e9f`, DA-12 `145a959374721b5f81ff33cd1ec6c51665337f76`, MOD-30 `c22eeb15c74c20ec1d1c14b7faa17b64c567d10c`, MOD-32 `ccc78d9e071d24ce2eca99562dec4698e6fa1b1f`, MOD-34 `e6dea11ff43bba99b3566176347ea705b33293a6`, MOD-35 `d4d01f029a2e1b117b10fb04b6ddc679a946c514`. Zgodne z poprzednimi odczytami.
- Źródło zewnętrzne sprawdzone także na obrazach stron 57–58: D. Marker, *Model Theory of Differential Fields*, MSRI Publications 39 (2000), https://library.slmath.org/books/Book39/files/dcf.pdf, tw. 2.2 i 3.2, wn. 3.1 i 3.3 oraz uwaga o nieminimalności po wn. 3.3. Twierdzenie Morleya–Shelaha pozostaje przytoczone, nie jest dowodzone lokalnie.

## Drugi czysty odczyt zmienionej jednostki

Zakres 148–158 w kontekście dowodu 140–202. Skończoność zdania zapewnia dostępność odrębnych świeżych zmiennych; zastąpienie stałych nie powoduje przechwycenia zmiennych związanych. Eliminacja kwantyfikatorów w języku podstawowym nie wprowadza dodatkowych zmiennych wolnych, a równoważność obowiązuje przy każdym wartościowaniu. Po przywróceniu nazw parametrów prawdziwość zdania bez kwantyfikatorów zależy wyłącznie od wspólnego podciała różniczkowego. W przypadku braku nazw stosuje się QE bez podstawienia. Rozumowanie nie zakłada przeliczalności K. Dalsza identyfikacja modeli T_K i zachowanie liczby kardynalnej nie zależą od zmiany redakcyjnej. R3 PASS, S3 PASS, szczegółowość PASS. Brak nowych poprawek. Zachowano poprzednią stabilizację trzech pozostałych dowodów, bez jej powtarzania. Stabilizacja wszystkich czterech dowodów: 2/2.

## Odrębny sceptyczny odczyt

| Wiersze | Jednostka i próba podważenia | R3 | S3 |
|---|---|---|---|
| 23–36 | Typy nad A obejmują realizacje w rozszerzeniach elementarnych, nie tylko realizacje w M. n dodatnie, A może być puste. | PASS | PASS |
| 37–105 | Podciało różniczkowe F jest przeliczalne również dla pustego A. Jądro ewaluacji jest właściwe i pierwsze, bo homomorfizm zachowuje jedynkę i trafia do ciała; QE gwarantuje iniekcję typów w ideały, bez niepotrzebnej surjektywności. Ritt–Raudenbusch stosuje się do jednej derywacji i charakterystyki zero. Ograniczenie typów jest surjektywne poprzez tę samą realizację w N. | PASS | PASS |
| 107–115 | Definicja wymaga rzeczywistego rozszerzenia i zanurzeń ustalających K, nie minimalności ani jednoznaczności zanurzenia. | PASS | PASS |
| 117–131 | Twierdzenie zewnętrzne dotyczy dowolnego zbioru parametrów w modelu teorii omega-stabilnej; nie zastosowano twierdzenia MOD-34 dla przeliczalnego języka z nieprzeliczalnie wieloma nazwami. | PASS | PASS |
| 133–202 | QE i diagram K zapewniają identyfikację modeli T_K z rozszerzeniami K. Elementarność zanurzeń w języku rozszerzonym wynika z elementarności w podstawowym i ustalania K. Izomorfizm wynika z jednoznaczności modelu pierwszego, nie z samych wzajemnych zanurzeń. Równość liczby kardynalnej wynika z zanurzenia w model tej samej liczby kardynalnej. | PASS | PASS |
| 204–205 | Nie utożsamiono pierwszości z minimalnością; uwaga zgodna z Markerem, s. 58. | PASS | PASS |
| 207–218 | Jawny nowy kontekst: ciało różniczkowo domknięte, n dodatnie, R i operacje V_K, I_K oraz generowanie radykalne. | PASS | PASS |
| 219–257 | S dowolne, w tym puste. Skończona baza H wybrana z {S}, nie założono H⊆S. Jeżeli {S}=R, nie ma f poza nim i odwrotna inkluzja jest automatyczna. Jądra ewaluacji są radykalne; nierówność f≠0 przechodzi przez domknięcie egzystencjalne. Dla ideału różniczkowego [J]=J. | PASS | PASS |
| 259–281 | Obie kompozycje są tożsamościami na wskazanych rodzinach. R odpowiada zbiorowi pustemu; dla ideału właściwego zbiór zer jest niepusty. Kryterium pierwszości DA-12 stosuje się do niepustego domkniętego zbioru. | PASS | PASS |

Sceptyczny odczyt: brak nowych defektów R3, S3 i braków argumentacji w odczytanym lokalnym zakresie. Cztery dowody 2+1; bez nowych przykładów.

## Kontrola statyczna i granice odbioru

Skrypt lokalny: poprawnie zagnieżdżone środowiska, 4 dowody, 5 unikatowych etykiet, 16 różnych celów odsyłaczy (licznik statyczny; nie jest to produkcyjny resolver). Nie wykonywano kompilacji, CI, pełnego resolvera ani pełnego przeszukania archiwów. Nie aktualizowano ITER6 i rejestrów. Nie nadawano formalnych statusów DK-01, DG-01 ani E3. Sekcje 1–4 mają pięć zgłoszonych lokalnych poprawek, które nie zostały zapisane w repozytorium. Lokalny odbiór sekcji 5–6 nie obejmuje ich ani przyszłego zintegrowanego blobu.

Następny krok: przekazanie właścicielowi DA kompletnego uzupełnienia i raportów, uzgodnienie przydziału, zapis sekcji 5–6 wraz z pięcioma naprawami w sekcjach 1–4; następnie odbiór zmienionych jednostek i integracja zgodnie z AGENTS. Nie powtarzać zgodnych lokalnych odczytów, o ile identyczność źródła i zależności po integracji jest wykazana.
