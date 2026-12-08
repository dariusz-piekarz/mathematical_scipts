# ALG — końcowy odbiór techniczny i PDF (08.12.2026)

Migawka walidacji `43a2de4227e27d2f441c72994918b0169766f1aa`, workflow 48019529335, cztery zadania SUCCESS. Na gałęzi `d647bb5f53cefc1782848429e76ef8b6d2860e39` wszystkie 25 blobów źródłowych ALG identyczne z migawką CI. Zmiany równoległe dotyczą DA i nie były modyfikowane.

## Resolver i regresje

Pierwszy przebieg 48019259311: resolver 486/486, w tym 23 aliasy, 0 nierozwiązanych. Ścisły test regresyjny wykazał cztery nieaktualne oczekiwania. Bezpośredni odczyt TeX potwierdził ALG-01 w. 668 (TG-02 zamiast historycznego AA-21), ALG-16 w. 901, 968, 1156 (3 wystąpienia odsyłacza do kohomologii snopów skręconych), w. 1560, 2257 (2 do zanikania kohomologii afinicznej), ALG-21 w. 3051 (1 odsyłacz do wymiaru orbity). Korekta wyłącznie testu w ba2b49d. Workflow rozszerzono o ponawianie walidacji po zmianach źródeł, aliasów i testów (43a2de4).

Końcowy resolver, zadanie 147316863482: manifesty 3/3 PASS, pełny indeks kanoniczny, 486/486 odsyłaczy czytelniczych objętych filtrem ALG (wychodzących oraz przychodzących identyfikowanych przez właściciela lub kwalifikator), 23 rozwiązane przez alias, 0 błędów; ścisły test grafu PASS. Nie przypisujemy temu wynikowi odbioru całej aplikacji ani wszystkich jej odsyłaczy.

## PDF i logi

| Tom | Zadanie CI | Artefakt | Strony | SHA-256 PDF |
|---|---:|---:|---:|---|
| I | 147316862828 | 16148608972 | 209 | 32700f4c37781fa8dd8770746f805d20d93aa7d0a1ba2a0e32693320e04b34f0 |
| II | 147316863327 | 16149457620 | 431 | 6a6857ab8761e9406069ea5a79bc81154b5bb7742d2701e964a840539d23f5a1 |
| III | 147316863390 | 16149178473 | 48 | df0d2357d266e84a1d5fee1f2c3ba8a069b5410589260dba457c4c58ce5158f3 |

Kompilacja i kontrola logów wszystkich tomów SUCCESS (brak błędów i nierozwiązanych odsyłaczy LaTeX). Pobrano rzeczywiste artefakty; 688/688 stron wyrenderowano i obejrzano na 12 zbiorczych podglądach układu, wybrane strony w powiększeniu. Automatyczny odczyt tekstu wszystkich stron: 0 pustych stron i 0 słów poza fizyczną kartką. Kontrola powiększenia ostrzeżenia 0,54266 pt (tom II, ALG-16, drukowana strona 142) potwierdziła brak obcięcia tekstu; nie zmieniano źródła z powodu nieistotnego przekroczenia szerokości łamu. Odbiór dotyczy układu, nie powtórnego odczytu matematycznego każdej strony w pełnej rozdzielczości.

Fizyczne zakresy PDF (numeracja od 1):
- tom I: ALG-00 8–27, 01 28–48, 02 49–60, 03 61–68, 04 69–130, 05 131–149, 06 150–161, 07 162–173, 08 174–184, 09 185–196, 10 197–209;
- tom II: ALG-11 7–25, 12 26–45, 13 46–68, 14 69–110, 15 111–136, 16 137–161, 17 162–201, 18 202–225, 19 226–256, 20 257–367, 21 368–431;
- tom III: ALG-22 4–23, 23 24–34, 24 35–48.

## Formalna rewalidacja

W każdym z rejestrów E3 i DG-01 poprzedni raport 2026-12-08-ALG-final-technical-revalidation-02.md udokumentował zaakceptowaną rewalidację materiałową 17 zmienionych blobów. Wszystkie 17 odpowiada aktualnym źródłom z pomyślnego CI; pozostałych osiem reviewed_blob już zgodnych. Podstawa aktualizacji reviewed_blob: wcześniej udokumentowana rewalidacja materiałowa + obecny odbiór techniczny. Historycznych clean_audit_evidence i dependency_blobs nie przepisujemy; nie deklarujemy nowych pełnych audytów. Globalna bramka terminologiczna biblioteki i prace DA pozostają odrębne; ostatnie stwierdzone cztery nierozstrzygnięte przypadki nie dotyczyły ALG.
