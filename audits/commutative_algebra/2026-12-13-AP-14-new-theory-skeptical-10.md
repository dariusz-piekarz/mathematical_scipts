# AP-14 — sceptyczny odbiór nowej teorii i domknięcie matematyczne, partia 10 (13.12.2026)

AP-owner; gałąź ap-14-inactive-draft-2026-12-13. AGENTS.md odczytany; punkt wznowienia 09, commit 5979b0c42f42a12be5dcfef5d19dd87a155d7c72. Źródło AP-14 8cd0d8359d7af5abfa8d8a4205bf11b3764311ad, zgodne z oboma czystymi odczytami 08–09; zależność AP-13 6f94b4be566c2eaeb61267d2771c7e36b4518936. Odrębny sceptyczny odczyt dwóch nowych jednostek, bez ponawiania historycznego zakresu.

## Próby podważenia

- ap:def:adic-filtration: brak lokalności, noetherowskości i skończonego generowania nie wpływa na istnienie podmodułów I^rM. Warunek F^0M=M jest zgodny z unitarnością M oraz I^0=A, także dla A=0. I=A i M niezerowy daje filtrację nierozdzieloną, co nie przeczy definicji. I=0 daje wszystkie dodatnie składowe filtracji zerowe. Nie wymaga się, by dowolna filtracja malejąca była adyczna, rozdzielona lub stabilizowała się. Nie pomylono filtracji z gradacją.
- ga:def:local-associated-graded, nowa część modułowa: jeśli klasa a lub v jest zerowa w swojej składowej, iloczyn należy do I^(p+r+1)M, więc działanie nie zależy od reprezentanta również przy zerowym czynniku w ilorazie. Nie użyto dzielenia, skracania ani braku dzielników zera; dla dowolnych reprezentantów różnica aw+uv+uw ma wymaganą przynależność do potęgi ideału razy M. Dwa nawiasowania działania dwóch skalarów na klasę modułową dają tę samą klasę abv; jeżeli pośredni iloczyn znika w ilorazie, jego dalszy iloczyn również znika w odpowiedniej składowej. Skończone nośniki gwarantują skończoność sum i jednoznaczne rozszerzenie działania. Nie zakłada się równości stopnia niezerowego iloczynu w przypadku zerowego wyniku; warunek gradacji to przynależność do właściwej składowej. Dla I=A obie sumy proste są zerowe, dla I=0 skoncentrowane w stopniu zero, dla M=0 wszystkie składowe modułu zerowe. Nie potrzeba rozdzieloności filtracji, zupełności ani jej rozszczepienia. Składowa stopnia zero M/IM ma naturalne działanie A/I. Konstrukcja zgodna z definicją modułu z gradacją w AP-13, ujemne składowe modułu są zerowe.

| Jednostka | R3 | S3 | Sceptyczny odczyt |
|---|---|---|---|
| ap:def:adic-filtration | PASS | PASS | PASS |
| ga:def:local-associated-graded — nowa część gr_I M | PASS | PASS | PASS |

Brak koniecznych poprawek. Nowa teoria: dwa czyste odczyty i sceptyczny odbiór 2+1 zakończone na tym samym blobie. 16 historycznych jednostek (10 dowodów, 3 przykłady) rozliczono w 06–07, bez powtarzania ich matematyki. Pokrycie merytoryczne DK-01 (R3 i S3) uzgodnionego szkicu zamknięte, włącznie z kontekstami; formalne wpisy E3/DG-01 oraz odbiór techniczny i aktywacja pozostają otwarte. Nie ma nowych przykładów. Nie uruchomiono kolejnej kontroli statycznej na identycznych wejściach.

Następnie: uzgodnić aktualną bazę ITER6 i stan PR #46, ograniczone przekazanie 16 jednostek ALG-17/18, rozliczyć geometryczne konteksty, odsyłacze, aliasy, importerów, archiwa, manifesty i rejestry. Dopiero po spójnej aktywacji odbiór techniczny właściwego zakresu CI/PDF i integracja. Bez ponawiania matematyki AP-13/14.
