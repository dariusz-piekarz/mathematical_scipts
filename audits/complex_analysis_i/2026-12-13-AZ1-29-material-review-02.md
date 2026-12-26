# AZ1-29 — szkic sekcji 2, obszary Jordana i twierdzenie Carathéodory'ego

13.12.2026. Przydział czatu AZ I z planu zachowany; gałąź az1-29-boundary-2026-12-13. Źródło: drafts/pl/complex_analysis_i/29-zachowanie-na-brzegu.tex, commit afe500bd0c5af7a589d573196fd7bf7f10b81177, blob 6a8241e73ac8dfc8b7816fd37015bafa26027951; poprzedni blob 95d3452f8ae3c93fbe440108a88f8b3b4effc860. Sekcja 1 niezmieniona merytorycznie. Odczytano AGENTS.md na gałęzi roboczej (763afaeca98643e8f8aed77158cfb218cd010b2c), DG-01, standardy terminologiczne i CI, dokumenty E3/DG-01/DK-01, lokalny i globalny plan, katalog, inwentaryzację oraz rejestry M/E/kanoniczny (szkic nieaktywny). Nie zmieniano ITER6.

## Kwerenda i kontrakty
- Pełne drzewo gałęzi (nieucięte) sprawdzono nazwami Jordan/Schoenflies/Carathéodory/Christoffel; nie odnaleziono osobnego źródła odpowiedniego dla twierdzenia. Celowana kwerenda treści: AT-05, AT-10, AT-20, TO-25/26, AZ1-07/25/28, brak dosłownych trafień dla Jordana/Schoenfliesa/Carathéodory'ego. Szersza próba kwerendy przekroczyła limit wywołań; kompletna kwerenda semantyczna aktywnych i archiwalnych źródeł oraz materiałów Błockiego pozostaje otwarta. Brak trafienia nie jest dowodem braku duplikatu.
- Zewnętrzny kontrakt: płaskie twierdzenie Jordana–Schoenfliesa, niezależny dowód topologiczny S. S. Cairns, *An Elementary Proof of the Jordan-Schoenflies Theorem*, Proc. Amer. Math. Soc. 2 (1951), 860–867 (https://www.math.stonybrook.edu/~mlyubich/Archive/Topology/Jordan.pdf). Bibliografię zidentyfikowano, nie odtwarzano dowodu Cairnsa; bez kołowego powołania się na Carathéodory'ego. Potencjalny właściciel w topologii do rozstrzygnięcia po kwerendzie.
- AM2-30, blob 2d81b6fe775c2cf77edba2c7afe8cfcf264c2cbb: odczytano pełne sformułowania ma2:thm:multiple-change, ma2:eq:multiple-polar, ma2:thm:multiple-tonelli. AZ1-09 a4d65eb2a4b36b2d7c34be313b291b8da818c559 (cel zasady tożsamości potwierdzony w poprzedniej partii); AZ1-28 cc4de72fad9ec9defb980e93293668c87c721271, etykieta az1:thm:riemann-mapping obecna, kontrakt z poprzedniej partii. Lokalny odsyłacz do odbicia Schwarza z sekcji 1. Bez powielania istniejących dowodów.

## Zakres szkicu
Sekcja 2, wiersze ok. 276–729, 7 numerowanych jednostek (1 definicja, 4 lematy, 2 twierdzenia), 6 dowodów:
- az1:def:jordan-domain: definicja krzywej i obszaru Jordana.
- az1:lem:jordan-closed-disk-model: model topologiczny domknięcia i jednospójność.
- az1:lem:disk-outside-boundary-cap: spójność drogowa przez zmianę kąta i odcinek radialny.
- az1:lem:small-boundary-arcs: skończona całka pola, Cauchy–Schwarz, wybór promieni, oszacowanie średnicy obrazu bez uprzedniego przedłużenia.
- az1:thm:jordan-continuous-extension: kontrola obrazów czapek, jednoelementowy zbiór graniczny, ciągłość na całym domknięciu, surjekcja brzegu.
- az1:lem:jordan-boundary-fibers: przecięcie zstępujących zbiorów zwartych spójnych i utożsamienie z włóknem.
- az1:thm:caratheodory-jordan: niejednopunktowe włókno zawiera łuk, odbicie Schwarza i zasada tożsamości, sprzeczność, homeomorfizm oraz przejście do dwóch obszarów Jordana.

Kontrola statyczna przy zapisie: zbilansowane środowiska, brak powtórzonych etykiet w całym szkicu, wszystkie lokalne ref mają cel w szkicu; w sekcji 2 9 lokalnych ref i 5 atlasref. Brak nowych przykładów. Nie uruchomiono checkoutu/kompilacji/walidatorów. Żadne R3/S3, 2+1, E3/DG-01/DK-01 ani CI/PDF nie zostały formalnie zaliczone; audyt naprawczy obu sekcji pozostaje otwarty. Przy odczycie naprawczym skontrolować również pierwsze użycia oznaczeń (w szczególności pochodne cząstkowe i zbędne I_r), źródłowe odsyłacze i brak kołowości. Dalsza sekcja: końce pierwsze (po kwerendzie), zbieżność jąder i Schwarz–Christoffel. Nie aktywowano szkicu ani nie zmieniono wcześniejszych odbiorów.
