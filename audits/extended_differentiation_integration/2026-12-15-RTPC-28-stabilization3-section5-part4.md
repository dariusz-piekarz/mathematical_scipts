# RTPC-28 — trzeci przebieg stabilizacji, sekcja 5, partia 4 (15.12.2026)

Kontynuacja partii 3 w tym samym kroku wykonawczym. Blob wejściowy i końcowy b3118b954d674197140c7889836bdbc89700bc57. Zakres: rem:lcs-pettis15b i końcowa uwaga o zakresie teorii; dwie jednostki bez nowych dowodów.

- Pettis w przestrzeniach lokalnie wypukłych — PASS: Hausdorffowskość i lokalna wypukłość zapewniają rozdzielanie punktów przez ciągłe funkcjonały. Reprezentacja wymagana dla każdego zbioru mierzalnego. Funktorialność względem ciągłych operatorów liniowych wynika przez złożenie funkcjonałów, bez założenia zupełności przestrzeni docelowej.
- Kontrprzykład — PASS: c_0(N;K) zupełna, miara atomowa o masach 2^{-n}, n≥1, funkcja f(n)=2^n e_n skalarnie całkowalna, całka Dunforda po N odpowiada ciągowi jedynek poza kanonicznym obrazem c_0. Poprawne przywołanie kontrprzykładu RTPC-25.
- Porównanie całek — PASS: ciągłość na zwartym odcinku i zupełność ciągowa zapewniają całkę Riemanna; funktorialność i zgodność całek skalarnych dają reprezentację po całym odcinku, a jeśli całkowalność Pettisa zachodzi, równość wartości obu całek. Nie wyciąga się nieuzasadnionego wniosku o reprezentacji po każdym zbiorze mierzalnym.
- Zakres — PASS: poprawne rozróżnienie wszystkich pięciu całek i pochodnej dystrybucyjnej od słabej punktowej; równania ewolucyjne i cząstkowe wyłączono z rozdziału. Brak automatycznego rozdzielania punktów przez dual bez lokalnej wypukłości.

Potwierdzono trzy jawne cele odsyłaczy: RTPC-25 ex:dunford-not-pettis15b (blob 88cbd3ebd86ad248036ba46e53c5c93a6ec53868), RTPC-21 thm:riemann-existence15a i thm:riemann-functorial15a (blob 0c7bc3f997284e84aafd2e0b6f2cfaecdb3454c3). Bez zmian źródła, pełnego resolvera i CI/PDF.

Trzeci przebieg domknięty: 36/36 jednostek, 27/27 dowodów, 5/5 przykładów, wszystkie pięć sekcji PASS, zero korekt. Liczebność jednostek, dowodów i przykładów dodatkowo potwierdzona bezpośrednio w pliku źródłowym. Drugi przebieg także zakończony bez korekt na tym samym blobie (raport końcowy 35987b9f6724cbccfe3ca19fa2108fc20205185b). Pierwszy przebieg zawierał korekty, nie jest liczony jako czysty. Stan stabilizacji matematycznej 2/2; sceptyczny odbiór jeszcze otwarty. DG-01 in_progress, E0 według dotychczasowych raportów; rejestry kanoniczne niezmienione.

**RTPC-28 — Następnie:** sceptyczny odbiór, sekcje 1–2 łącznie — testy granicznych hipotez, konstrukcji RNP i obu dowodów charakterystyki przez krzywe Lipschitza, kontrprzykładów oraz zastosowania do BV. Bez ponawiania stabilizacji, pełnego resolvera ani CI/PDF.
