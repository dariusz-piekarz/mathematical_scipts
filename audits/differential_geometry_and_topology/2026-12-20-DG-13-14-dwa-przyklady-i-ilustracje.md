# DG-13/14: dwa przykłady i domknięcie integracji ilustracji

Zakres zatwierdzony przez użytkownika: dwa samodzielne przykłady oraz przypięcie dwóch pozostałych oryginalnych wykresów do ich etykiet. Baza: `a388525cbc6785729b49e177eaac5bc8f03d9f8e`.

| Zakres | Etykieta | Blob przed zmianą | Blob po zmianie |
|---|---|---|---|
| DG-13, geodezyjne torusa obrotowego | `prz:geodezyjne-torus-obrotowy` | `b4b63a78e859a905f7fb728a2bc930c16c8afc87` | `f5709468c5d9b0cf15dd436f8feacd606f147a33` |
| DG-14, katenoida i helikoida | `prz:katenoida-helikoida` | `733cfb374101c82466412d60486491dfbe409581` | `9c37b778ec2f2723b6fee36def1ee5a7afc9af15` |

- **Odczyt naprawczy:** odchylenia prędkości nie utożsamiono z błędem położenia. Krzywiznę średnią odróżniono od parametryzacji oznaczonej przez H. Ostateczne osadzenie DG-14 następuje po zakończeniu poprzedniego dowodu.
- **Bezpośredni odczyt nowej delty (direct_e3_review, E3/DG-01):** teoria i dowody samodzielnych wyników 0/0 (nie dodawano twierdzeń); przykłady z rachunkiem 2/2. Sprawdzono indukowaną metrykę torusa, symbole Christoffela, pierwszą całkę i energię; sprawdzono pochodne obu parametryzacji, wspólną metrykę, krzywiznę Gaussa i znikanie krzywizny średniej. Rachunki potwierdzono niezależnym przeliczeniem w SymPy.
- **S3 delty:** w obu przykładach sprawdzono typy, dziedziny, znaczenia parametrów i pierwsze użycia. **R3 delty:** sprawdzono dodatniość współczynników metryki, przypadki południka i obu geodezyjnych równoleżników oraz warunek lokalności izometrii; reguła kojarzenia punktów nie schodzi przez okres katenoidy.
- **Odbiór lokalny:** dwa przebiegi pdfLaTeX dla DG-13/14 z preambułą skryptu, oba lokalne odsyłacze rozwiązane; nowe przykłady obejrzano na stronach 13 i 34. SHA-256 PDF: `49a95f0a3878f12b81d7d9024dd2079cda796255df3777c8e98ce66885af9169`. Projekcja nie obejmuje zewnętrznych rozdziałów potrzebnych do reszty odsyłaczy. Testy zasobów i kontraktu przeglądarkowego oraz próbę obu kotwic, parametrów i przypadków szczególnych w Chromium zaliczono.
- **Granice odbioru:** nie nadano E3/DG-01 żadnemu całemu rozdziałowi. Nie powtarzano audytu niezmienionej treści ani pełnego CI/PDF Atlasu. Stan rysunków z zatwierdzonego archiwum DG: 41/41; zarejestrowane wykresy w aplikacji: 351.
