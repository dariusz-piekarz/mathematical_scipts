# RRZ 01–34 — globalny odbiór

34/34 rozdziałów po dwóch niezależnych audytach matematycznych (dodatkowy sceptyczny dla ciężkich dowodów), dwóch DG-01, E3, R3 i S3. Trzy osobne audyty globalne: audits/ordinary_differential_equations/2026-12-24-RRZ-global-spojnosc-merytoryczna.md, audits/ordinary_differential_equations/2026-12-24-RRZ-global-notacja.md, audits/ordinary_differential_equations/2026-12-24-RRZ-global-jezyk.md. Rewalidacja delty zakończona, ostatnie wskazane usterki typograficzne w RRZ17/24/30/31/34 poprawione. Zmiany układu: przeniesienie syntezy RRZ03 do wstępu, skrócenie redundantnego opisu RRZ31, zwarty spis treści. Łącznie 179 sekcji, 219 bloków dowodowych, 190 przykładów, 461 etykiet, 533 odsyłacze wewnętrzne bez braków, 116 użyć odsyłaczy zewnętrznych. 512 całek z pełnym zapisem. Dedykowane CI, końcowy resolver i test graficzny: oczekują na wynik.

5 ilustracji Plotly zakotwiczonych w odpowiednich miejscach Reader: równanie logistyczne, postać normalna bifurkacji Hopfa, sztywny mod, oscylator, numeryczne zagadnienie brzegowe. 5000/5000 prób matematycznych, 5/5 kontroli node --check. Lokalny launch Chromium niedostępny (brak binarnego Chromium); dodano odrębną bramkę przeglądarkową dedykowanego CI. Nie uznano jej z góry za zaliczoną.

## Delta po bramce terminologicznej
Globalna bramka notacji 51484933165 wskazała trzy przypadki `embedding-context` (RRZ04, RRZ08, RRZ14), w których słowo „włączenie” oznaczało dodanie punktu do przedziału, przedłużenie rozwiązania do końca lub rozpoczęcie wymuszenia, a nie osadzenie. Zastąpiono je odpowiednimi jednoznacznymi sformułowaniami, bez zmiany matematyki. Zaktualizowano manifest i świadectwa blobów tylko zmienionych rozdziałów. Odbiór wcześniejszego testu 51484933184 / 159106336954: 5 ilustracji, 10 przebiegów przeglądarkowych desktop/mobile PASS (pliki i kotwice, sterowanie, brak błędów JS i przepełnień poziomych). Ponowna bramka notacji oczekuje.

## Delta resolvera i Reader
Canonical 51484933264 ujawnił trzy nierozwiązane odsyłacze RRZ-26. Właściwe etykiety istnieją w źródłach TOP-22 i TOP-04 (sprawdzono literalnie w plikach AT o numerach 22 i 04); właściciel w aktualnym parserze to TOP, a AT jest historycznym kluczem wykresów. Zmieniono wyłącznie identyfikator właściciela, nie treść twierdzeń. Dodano profil preambuły RRZ do Reader na podstawie kanonicznego przedziału przed `begin{document}` w książce. Dedykowane CI 51484933184 / 159106337152: manifest i PDF 34 rozdziałów PASS; lokalny skład finalny 264 strony. Ponowny resolver oczekuje.

## Odbiór techniczny
- Dedykowany RRZ 51485529354 PASS: manifest, pełny skład 34 rozdziałów, artefakt 17725894847, oraz 5 ilustracji Plotly (10 przebiegów desktop/mobile); bramka notacji 51485529352 PASS i języka 51485529358 PASS.
- Lokalny finalny PDF 264 strony, SHA256 aad9fdaa4f54a3e66ff710c7f277f72a8a5b7cb575a05dd5de5699e85c1d8efa, odbiór wizualny całej wersji globalnej i zmienionych stron; dedykowany CI artefakt RRZ-PDF 17725894847.
- Canonical 51485529350: indeks, preambuła Reader, resolver, bramka nowych braków i graf PASS, 0 nierozwiązanych i 0 nieprawidłowych powiązań; cały workflow FAIL wyłącznie terminalna bramka chart (4 użycia w dwóch archiwalnych plikach DG Donaldsona, nie RRZ).
- Chart terminology — mapa 51485529423 PASS; globalna notacja 51485529352 PASS po usunięciu trzech niejednoznacznych kontekstów słowa włączenie. Polska terminologia 51485529358 PASS. Macierzowa terminologia, presnop, reguły miar w bramce języka PASS.
- Preambuła RRZ usunęła missing_book_profile. Test wykresów 159108313044: 5/5 przy szerokości 1024 px, 5/5 przy 390 px, rzeczywiste Chromium i Plotly 3.3.1; niezależna kontrola matematyczna 5000/5000. Kotwice źródłowe i rejestracja Reader potwierdzone.
- Linear and control theory manifest validation 51485529515 dotyczy niezmienionego AL i nie jest bramką RRZ; nie wprowadzono zmian poza RRZ. Nie przypisujemy pełnego PASS wszystkim workflow repo.

Formalny odbiór M/E/J/R/CI/PDF/S tylko dla rozdziałów RRZ z identycznym blobem, bez podnoszenia wyników innych tomów.
