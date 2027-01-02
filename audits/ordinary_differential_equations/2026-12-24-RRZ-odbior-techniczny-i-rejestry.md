# RRZ 01–34 — odbiór techniczny i formalne rejestry

Zatwierdzony commit źródłowy: f6369d81369030efb70b2a5a887fd44a819952d4. Wszystkie 34 źródła zgodne dokładnie z wpisami manifestu (Git SHA, SHA256 i rozmiar). Dwa niezależne audyty matematyczne, dwa DG-01, E3, R3, S3 per rozdział; trzy osobne audyty globalne oraz kontrola delty zakończone. Raport: audits/ordinary_differential_equations/2026-12-24-RRZ-global-odbior.md.

## Dowody techniczne
- Dedykowany RRZ 51485529354 PASS: manifest, pełny skład 34 rozdziałów, artefakt 17725894847, oraz 5 ilustracji Plotly (10 przebiegów desktop/mobile); bramka notacji 51485529352 PASS i języka 51485529358 PASS.
- Lokalny finalny PDF 264 strony, SHA256 aad9fdaa4f54a3e66ff710c7f277f72a8a5b7cb575a05dd5de5699e85c1d8efa, odbiór wizualny całej wersji globalnej i zmienionych stron; dedykowany CI artefakt RRZ-PDF 17725894847.
- Canonical 51485529350: indeks, preambuła Reader, resolver, bramka nowych braków i graf PASS, 0 nierozwiązanych i 0 nieprawidłowych powiązań; cały workflow FAIL wyłącznie terminalna bramka chart (4 użycia w dwóch archiwalnych plikach DG Donaldsona, nie RRZ).
- Chart terminology — mapa 51485529423 PASS; globalna notacja 51485529352 PASS po usunięciu trzech niejednoznacznych kontekstów słowa włączenie. Polska terminologia 51485529358 PASS. Macierzowa terminologia, presnop, reguły miar w bramce języka PASS.
- Preambuła RRZ usunęła missing_book_profile. Test wykresów 159108313044: 5/5 przy szerokości 1024 px, 5/5 przy 390 px, rzeczywiste Chromium i Plotly 3.3.1; niezależna kontrola matematyczna 5000/5000. Kotwice źródłowe i rejestracja Reader potwierdzone.
- Linear and control theory manifest validation 51485529515 dotyczy niezmienionego AL i nie jest bramką RRZ; nie wprowadzono zmian poza RRZ. Nie przypisujemy pełnego PASS wszystkim workflow repo.

Formalny odbiór M/E/J/R/CI/PDF/S tylko dla rozdziałów RRZ z identycznym blobem, bez podnoszenia wyników innych tomów.
