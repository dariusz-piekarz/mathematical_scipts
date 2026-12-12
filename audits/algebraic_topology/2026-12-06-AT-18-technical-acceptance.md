# AT-18 — odbiór techniczny i formalne E3 / DG-01 (2026-12-06)

Źródło: chapters/pl/algebraic_topology/18-homologia-morse-a-od-punktow-krytycznych-do-homologii-singular.tex; blob dbf5851c1ae440ecbdf7dcd7fdd04e5f5df15328, commit b12f9ce640cfb37c1a1b33f3ef6ca8897892eb85. Potwierdzono niezmienność czterech sprawdzanych zależności oraz źródła od odbioru 2+1. Raporty:
- audits/algebraic_topology/2026-12-06-AT-18-stabilization-after-skeptical-01.md
- audits/algebraic_topology/2026-12-06-AT-18-stabilization-after-skeptical-02.md
- audits/algebraic_topology/2026-12-06-AT-18-skeptical-after-stabilization.md

## PDF i CI
Pobrano artefakt 15984350368 z run 47640689230 dla commit b12f9ce; archiwum zawiera PDF i trzy logi. PDF ma 318 stron; AT-18 zajmuje fizyczne strony 305–318 (14 stron). Wszystkie 14 stron wyrenderowano i obejrzano w czterech zestawieniach. Sprawdzono skład, wzory, dwa schematy, podział listingu na stronach 315–316 i zakończenie rozdziału. Nie wykryto nakładania ani uciętych bloków. Ekstrakcja tekstu każdej z 14 stron nie zawierała ?? ani U+FFFD. W logach brak overfull, brakujących znaków i błędów LaTeX; ostrzeżenie o nierozwiązanych odsyłaczach wystąpiło tylko w pierwszym przebiegu, nie w końcowym.
- AT-17–18 47640689230 PASS.
- AT-18–DG-18 47640689231 PASS.
- Bramka notacyjna 47640689150 PASS.
- Globalny AT 47640689139 FAIL — osobna kontrola, bez nadawania globalnego PASS.

Test wykonania niezmienionego listingu Plotly (61 ustawień suwaka) z wcześniejszego odbioru pozostaje aktualny. Nie testowano ponownie klikania w przeglądarce ani wydajności renderowania. Nie oceniano pozostałych 304 stron PDF w tej iteracji.

## Decyzja
E3 i DG-01 dla AT-18 na wskazanym blobie: PASS. 10 dowodów, 4 przykłady, 2 schematy, 1 listing, 13 etykiet, 9 celów atlasref i 4 sprawdzane zależności. Zapis w katalogach example_detail_audit.json i global_detail_audit.json; CI/PDF w audit_registry.json. Nie zmieniano źródeł TeX, innych rozdziałów ani historycznej migawki global_library_inventory.json. Globalny audyt cykliczności i globalny CI pozostają otwarte. Następny rozdział AT-19.
