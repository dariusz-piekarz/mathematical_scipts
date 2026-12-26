# AZ1-29 — audyt naprawczy, partia 2: sekcja 3, początek

13.12.2026. Przydział AZ I, gałąź az1-29-boundary-2026-12-13. Odczyt ręczny API na db8508bcd35bcd5ddb75ac50c0eafd6bd13170cb. AGENTS 763afaeca98643e8f8aed77158cfb218cd010b2c, standardy DG-01, DK-01, terminologii, CI, szczegółowości, przykładów, pilotaż, plan, katalog, inwentaryzacja i rejestry odczytane w dostępnym zakresie. Brak checkoutu wykonawczego.
Źródło drafts/pl/complex_analysis_i/29-zachowanie-na-brzegu.tex. Przed: 2fb75e74f82ab1b6af847001f8d7edf987a61449; po: 91607c39fe09b83404488551445be48b8d27d316, commit 275da8f886c1f2cd767a92e50223191c8aa1798d. Zakres wiersze 794–1219 przed i 794–1283 po (do końca lematu prime-chain-equivalence, wraz z odstępem). 9 jednostek, 6 dowodów, tekst ciągły. 26 lokalnych zamian, bez nowych jednostek lub przykładów.

| Jednostka | R3 | S3 | Uzasadnienie i naprawa |
|---|---|---|---|
| az1:def:crosscut | bez defektu | doprecyzowano | Średnica, homeomorfizm na obraz, końce niezależne od parametryzacji, względna domkniętość. |
| az1:lem:prime-radial-limits | uzupełniono uzasadnienie | poprawiono | Rzeczywisty dyfeomorfizm, jakobian, borelowskie przedłużenie przez zero, czynnik 2r, pochodna radialna, Cauchy, Fatou, zupełność miary i okresowość. |
| az1:lem:prime-small-preimages | uzupełniono uzasadnienie | poprawiono | Wybór pary z supremum, podciąg, rozłączność końców, stabilność łuków w lokalnej współrzędnej kątowej, ustalony kąt i zależność s_n(t), sprzeczność z włóknem zerowym. |
| az1:lem:prime-crosscut-preimage | uzupełniono uzasadnienie | poprawiono | Oszacowanie średnicy, zwartość i jednoznaczność przecięcia, moduł punktu granicznego, parametry dla obu łuków i twierdzenie o wartości pośredniej, rozłączność domknięć. |
| az1:lem:crosscut-separation | uzupełniono konstrukcję | poprawiono | Normalizacja Riemanna i odwrócenie, dwa łuki, względna domkniętość S, jawny prostokąt biegunowy, otwartość i spójność jego części, rozcięcie dysku. |
| az1:def:null-chain | doprecyzowano dobre określenie | poprawiono | Istnienie i jednoznaczność składowej V_a; warunki zstępowania i średnic, nie zakłada się zanikania średnic V_n. |
| az1:lem:prime-chain-escapes | uzupełniono uzasadnienie | doprecyzowano | K pusty, zwarty spójny L, dodatnia odległość od dopełnienia, jawna sprzeczność d <= |z-p_n| <= diam C_n, względny brzeg. |
| az1:def:prime-end | doprecyzowano dobre określenie | poprawiono | Zbiór łańcuchów, typ i relacja, iloraz względem relacji, odesłanie do następnego lematu. |
| az1:lem:prime-chain-equivalence | uzupełniono uzasadnienie | doprecyzowano | Zwrotność, symetria, przechodniość, jawny wybór indeksu k=n_m dla drugiej inkluzji, warunkowy podciąg i ogony. |

Odczyt naprawczy, nie czysta stabilizacja; brak kontrprzykładu do tez w odczytanym zakresie. Nie nadawano formalnego DK-01 ani E3/DG-01. Wszystkie etykiety rozdziału (50) zachowane, unikatowe; stos środowisk i lokalne ref/eqref bez brakujących celów; źródło przed i po audytowanym zakresie bajtowo identyczne z konstrukcji aktualizacji. Nie jest to produkcyjny resolver ani kompilacja.
7/7 wystąpień atlasref w tej partii do 7 celów odczytanych w rzeczywistych źródłach na przypiętej bazie:
- AM2-30 2d81b6fe775c2cf77edba2c7afe8cfcf264c2cbb: ma2:thm:multiple-change, ma2:eq:multiple-polar, ma2:thm:multiple-tonelli.
- AZ1-19 d08edb23eb4ac9f8a8e2568b3850f6473bad39bf: az1:cor:harmonic-log-modulus, az1:thm:harmonic-mean-value.
- ME-08 f3b6b0a687891c507585dabd9738ef8acad83c7b: thm:fatou.
- AZ1-28 cc4de72fad9ec9defb980e93293668c87c721271: az1:thm:riemann-mapping.
Lokalne kontrakty small-boundary-arcs i jordan-closed-disk-model odczytane. Kwerenda właściciela Jordana–Schoenfliesa oraz pełna kwerenda archiwalna nadal otwarte. Gałąź robocza odrębna od ITER6, nie integrowano i nie rewalidowano na ruchomym HEAD.

## Punkt wznowienia
Audyt naprawczy 19/44 jednostek, 15/35 dowodów, 2/5 pełnych sekcji i pierwsza partia sekcji 3. Następnie sekcja 3 od az1:def:prime-end-impression: zbiór graniczny, topologia, baza, niezależność od punktu bazowego, dalsze jednostki i twierdzenie o końcach pierwszych. Bez ponawiania AZ1-01–28; CI/PDF, stabilizacje 2+1, formalne odbiory i aktywacja otwarte.
