# AZ1-29 — pierwsza stabilizacja, partia 4: sekcja 3, część 3

13.12.2026. Przydział AZ I, gałąź az1-29-boundary-2026-12-13. Przypięty commit 0cfadeee5109a5e5eb23a7341d6a9e57ef28914f, źródło drafts/pl/complex_analysis_i/29-zachowanie-na-brzegu.tex, blob fc102c20998ce0b7408077fa4008fea15b5f1ce0. Wiersze 1570–2098, 5 jednostek i 5 dowodów, tekst ciągły. Porównanie zakresu z 20e166e31a971ea4487433d4fb0d88b723bceeea: zgodność treści (pominięto końcowe białe znaki). AGENTS.md 763afaeca98643e8f8aed77158cfb218cd010b2c, aktualny plan i odczyt reguł DG-01, DK-01, CI, E3; bloby rejestrów i inwentaryzacji z drzewa przypiętego commitu.

| Jednostka | R3 | S3 | Wynik odczytu |
|---|---|---|---|
| az1:lem:prime-chain-existence | PASS | PASS | Dodatniość i skończoność energii, zbieżność zmajoryzowana, wzór biegunowy, oszacowanie miary złych kątów przez d/4, wybór dwóch radialnych granic różnych i spoza zbioru skończonego, promień z nierówności całkowej. Parametryzacja przekroju i rozłączność części, długości 4+2+4 razy pierwiastek energii, identyfikacja sektora jako składowej, otoczenie punktu okręgu i oszacowanie 3d. Indukcja zapewnia zstępowanie, rozłączne domknięcia i zanik średnic. |
| az1:lem:prime-chain-disk-point | PASS | PASS | Opuszczanie zwartych dysków, zanik średnic przeciwobrazów, ograniczenie odciętego obszaru przez czapkę przy końcu przekroju. Zwartość i zstępowanie dają pojedynczy punkt okręgu; rozłączność kolejnych domknięć wyklucza jego przynależność do domknięcia dowolnego przekroju, wypukłe otoczenie od strony dysku leży w odpowiedniej składowej. |
| az1:thm:caratheodory-prime-ends | PASS | PASS | Równoważność łańcuchów wtedy i tylko wtedy, gdy ich przeciwobrazy wyznaczają ten sam punkt; oba kierunki przez współkońcowość lub zawieranie małych otoczeń. Surjekcja z konstrukcji łańcucha, bijekcja H na sumie rozłącznej, ciągłość H i odwrotności przez dwie inkluzje bazowe, zmiana punktu bazowego, jednoznaczność z gęstości i własności Hausdorffa. |
| az1:cor:prime-end-cluster-set | PASS | PASS | Równość zbioru granicznego i zbioru wartości granicznych przez charakterystykę ciągową oraz homeomorfizm; obie implikacje kryterium granicy, niepustość I(P), zwartość domknięcia ograniczonego obszaru i sprzeczność z dodatnią odległością od p. |
| az1:cor:prime-ends-jordan | PASS | PASS | Jednospójność i właściwość obszaru Jordana, zastosowanie twierdzenia Riemanna i twierdzenia o przedłużaniu do brzegu, ograniczenie złożenia dwóch homeomorfizmów. |

Brak nowych defektów wymagających poprawki w tej partii. Nie zmieniano źródła ani nie ponawiano wcześniej odebranych zakresów.

## Zależności i kontrola statyczna
4 wystąpienia atlasref do 4 celów w 3 źródłach: ME-08 f3b6b0a687891c507585dabd9738ef8acad83c7b (thm:dct), AM2-30 2d81b6fe775c2cf77edba2c7afe8cfcf264c2cbb (ma2:eq:multiple-polar, ma2:thm:multiple-tonelli), AZ1-28 cc4de72fad9ec9defb980e93293668c87c721271 (az1:thm:riemann-mapping). Bloby zgodne z audytem naprawczym. 23 wystąpienia lokalnych ref; wszystkie cele istnieją. Cały rozdział: 50 unikatowych etykiet, stos środowisk bez błędów, wszystkie lokalne ref/eqref mają cele. Odczyt ręczny API, nie produkcyjny resolver; brak checkoutu, bez CI/PDF. Kwerenda archiwalna i właściciel twierdzenia Jordana–Schoenfliesa pozostają otwarte.

## Punkt wznowienia
Pierwsza stabilizacja: 30/44 jednostek, 24/35 dowodów, 3/5 pełnych sekcji; sekcja 3: 20/20 jednostek, 15/15 dowodów. Następnie pierwsza stabilizacja sekcji 4 — zbieżność jąder Carathéodory'ego (7 jednostek, 5 dowodów), potem sekcja 5. Druga stabilizacja, sceptyczny odbiór, formalne DK-01, E3/DG-01, CI/PDF, aktywacja i integracja otwarte. Bez zmian ITER6 i ponawiania AZ1-01–28.
