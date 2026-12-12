# AT-18 — pierwszy audyt naprawczy (2026-12-06)

Faza: repair; clean: false; stabilizacja 0/2. Źródło końcowe c9d0ceaf126541b99f0c11108c4337c1798a60ae (041c325). Źródło wejściowe 6bfecb2d30efe64e7c7e50b7a09b91a4ade670b2. Nie nadawano formalnego E3/DG-01.

## Zakres zmian i kontroli
- 8f26bc1: lemat Morse'a (n=0, gładkość pierwiastka macierzowego); zupełność przepływu i liniaryzacja; struktura iloczynu włóknistego, globalny przekrój ilorazu; dokładny ciąg orientacyjny; znak brzegu niezależny od trajektorii i punktu pośredniego. Geometria sklejania przywołana z DG-18, bez powielania dowodu.
- c6b8b7b: uporządkowanie wartości według indeksu przy zachowaniu X, metryka po zmianie funkcji, dokładne ciągi par i trójek, identyfikacja kompleksu filtracji z homologią singularną nad Z, rdzenie i współrdzenie, funkcjonały z klas Thoma oraz porównanie podpisanych liczb przecięć. Twierdzenie o analitycznej kontynuacji wyodrębniono jako przywołany wynik zewnętrzny.
- 041c325: dokładność lokalizacji przy tensorowaniu z Q, teleskopowanie silnych nierówności i przypadek n=0. Cztery istniejące przykłady uzupełniono o rachunki hesjanów, warunek Morse'a–Smale'a, znaki trajektorii, jądro i obraz macierzy różniczki okręgu. Dla RP2 sprawdzono stabilne i niestabilne komórki oraz transwersalność; zachowano rachunek torsji. Dla interaktywnego torusa opisano indeksy i typy podpoziomów oraz odróżniono funkcję wysokości od sumy cosinusów. Nie dodano nowych bloków przykładowych.
- Poprawiono regresję terminologiczną (sekwencja -> ciąg): run 47637069216, job 146042612256, test test_tex_structure_terminology_and_canonical_book_sources.

## Test listingu
Odtworzono niezmieniony listing Plotly z aktualnego źródła i uruchomiono lokalnie. HTML 39302212 bajtów; 4 ślady; 61 kroków suwaka; indeks aktywny 30 i aktualizowane ślady 1,2,3. Dla każdego kroku sprawdzono maskę podpoziomu, współrzędne x=h i równanie torusa dla skończonych punktów obu krzywych. Dla h=-3 podpoziom pusty, dla h=3 cały torus. PASS wykonania i danych. Nie jest to odbiór klikania w przeglądarce ani test wydajności renderowania. Rozmiar HTML około 39 MB.

## Integralność
1125 wierszy, 10 dowodów, 4 przykłady, 2 schematy TikZ, 1 listing, 13 unikatowych etykiet, brak brakujących lokalnych ref/eqref, poprawne zagnieżdżenie środowisk.
Zweryfikowano 8 celów atlasref w DG-18 (blob 28c46447501f1bccb80d5ccf4b5eec34d47c92c5, 7 celów) oraz DG-19 (f585f65a9a43c38f3f3397729b31c46b821c45c7, 1 cel). Nie zmieniano DG-18, DG-19 ani innych rozdziałów. Pełny audyt zależności i cykliczności odrębny; w stabilizacji szczególnie sprawdzić, czy odsyłacze wzajemne DG-18/AT-18 oraz DG-19/DG-18 nie są zależnościami dowodowymi w obie strony. W szczególności sprawdzić dokładnie argument rdzeni i współrdzeni oraz założenia lokalno-globalnego twierdzenia o uchwycie.

## CI
Na c6b8b7b: AT-17–18 47637069145 PASS; AT-18–DG-18 47637069216 FAIL (terminologia); bramka notacyjna 47637069138 PASS.
Na 041c325: AT-17–18 47637511624 w toku; AT-18–DG-18 47637511559 w toku; bramka notacyjna 47637511563 PASS; globalny AT 47637511681 FAIL. Brak odbioru wizualnego PDF aktualnego źródła.

Pierwszy odczyt naprawczy objął wszystkie sekcje; następny etap: pierwszy niezależny odczyt stabilizacyjny, z kontrolą ostatnich zmian oraz zależności.
