# AT-17 — odbiór techniczny i formalne E3 / DG-01 (2026-12-06)

Źródło: chapters/pl/algebraic_topology/17-konstrukcja-pontriagina-thoma-i-podstawy-teorii-kobordyzmow.tex; blob adaa2c41ff42e048463350bdeb640555a23fc2ce, commit 1d1c22f3161d24a695facc0b942a2842cc0bd426. Wszystkie 7 sprawdzanych zależności oraz źródło zgodne z odbiorem 2+1. Raporty:
- audits/algebraic_topology/2026-12-06-AT-17-stabilization-after-skeptical-01.md
- audits/algebraic_topology/2026-12-06-AT-17-stabilization-after-skeptical-02.md
- audits/algebraic_topology/2026-12-06-AT-17-skeptical-after-stabilization.md

## PDF i CI
Pobrano artefakt 15981417022 z run 47634597423 (job 146034693154); archiwum zawiera PDF i trzy logi. PDF ma 313 stron, rozdział AT-17 zajmuje fizyczne strony 285–304 (20 stron). Wyrenderowano i obejrzano wszystkie 20 stron w czterech zestawieniach po 5 stron; sprawdzono podział stron, wzory, dwa schematy, listing i nagłówki. Nie wykryto nakładania ani uciętych bloków. Ekstrakcja tekstu dla każdej z 20 stron nie zawierała ?? ani U+FFFD. W logach nie stwierdzono overfull, brakujących znaków ani błędów LaTeX; ostrzeżenie o nierozwiązanych odsyłaczach wystąpiło wyłącznie w pierwszej kompilacji, nie w końcowej. 
- AT-17–18 47634597423 PASS.
- AT-17–DG-19 47634597451 PASS.
- Bramka notacyjna 47634597456 PASS.
- Globalny AT 47634597487 FAIL — osobna kontrola, bez nadawania globalnego PASS.

Test wykonania listingu Plotly z wcześniejszego odbioru zachowuje aktualność (listing niezmieniony). Nie przeprowadzano klikania w przeglądarce ani audytu wizualnego pozostałych 293 stron PDF.

## Decyzja
E3 i DG-01 dla AT-17 na wskazanym blobie: PASS. 12 dowodów, 8 przykładów, 2 schematy, 18 etykiet, 13 celów odsyłaczy w 7 sprawdzanych zależnościach. Zapis w katalogach example_detail_audit.json i global_detail_audit.json, CI/PDF w audit_registry.json. Nie zmieniano źródeł TeX, innych rozdziałów ani historycznej migawki global_library_inventory.json. Globalny audyt cykliczności i globalny CI pozostają otwarte. Następny rozdział AT-18.
