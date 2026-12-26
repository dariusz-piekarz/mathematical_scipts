# MT — kontrola dokumentacji MOD-01–MOD-09 (2026-11-28)

Powiązano aktualną kolejność dziewięciu pierwszych rozdziałów
books/pl/model_theory.tex z raportami z wcześniejszego skryptu
logiki i teorii mnogości. MOD-01–09 oznaczają tutaj pozycje w książce,
nie identyfikatory plików lub identyfikatory Atlasu.

| Pozycja MT | Dawny rozdział | Raport w audits/ | Porównanie źródła |
|---|---|---|---|
| 01 | 09 | logic_and_set_theory_ch09_audit_II_2026-11-21.md | identyczny blob 5015a7b838bebef105ccbe915c2e986e801e0c46 |
| 02 | 10 | logic_and_set_theory_ch10_audit_III_2026-11-21.md | identyczny blob e485fa9f7d45f8ec1bfb1ddc560a7d6a426fa40d |
| 03 | 11 | logic_and_set_theory_ch11_audit_III_2026-11-21.md | identyczny blob 21f1ddd49d26d6d42e26cb5495d0d79a9a7c65b9 |
| 04 | 12 | logic_and_set_theory_ch12_audit_III_2026-11-21.md | identyczny blob e6850a7115b66bc4e04fab52fbf7b9a6e9f3b456 |
| 05 | 13 | logic_and_set_theory_ch13_audit_IV_2026-11-21.md | identyczny z integracją e9de6a80af924a7b79548868e55742c9916531ce |
| 06 | 14 | logic_and_set_theory_ch14_audit_III_2026-11-21.md | identyczny z integracją e4b51af5e0d39e93b7113a1fba38a68909d2fb77 |
| 07 | 15 | logic_and_set_theory_ch15_audit_IV_2026-11-21.md | względem integracji f1072686681f05a1e4e9dbf74fb0213c28939a6f tylko dodane powiązania atlasref, deklaracja pomocnicza i puste wiersze |
| 08 | 23 | logic_and_set_theory_ch23_audit_III_2026-11-22.md | względem blobu 8bd52656a3175fb156fe235c9b89ac30ab1bbf46 dodano deklarację atlasref i zdanie z odsyłaczem do kryterium Tarskiego–Vaughta |
| 09 | 24 | logic_and_set_theory_ch24_audit_III_2026-11-22.md | względem blobu f69a3a237a7641fce84c6e6b5684a9d45ae1d06b dodano deklarację atlasref i zdanie wskazujące zwartość oraz dolne twierdzenie Löwenheima–Skolema |

Wszystkie dziewięć raportów odczytano. W sześciu przypadkach
potwierdzono identyczność źródła z audytowanym blobem lub integracją
audytowanego rozdziału. Dla trzech pozostałych porównano różnice:
nie usuwają ani nie modyfikują wcześniejszych dowodów. Potwierdzono
istnienie wszystkich pięciu nowych celów atlasref we wskazanych
plikach (aa:def:hom, def:mono-epi, thm:model-tarski-vaught,
thm:compactness, thm:downward-ls). Nie testowano kliknięć w interfejsie
aplikacji.

Wyniki należy czytać łącznie z MT-audyt-globalny-2026-11-28.md
oraz raportami kontrolnymi MOD-10–MOD-16. Dedykowane CI i PDF
z commitu d5ab2a770c0fdf40eeed4bd36732780eddf8a131 zakończyły
się sukcesem; źródła książki były zgodne z aktualną gałęzią podczas
poprzedniej kontroli. Nie uruchamiano ręcznie dodatkowych przebiegów.

Status: dokumentacja wszystkich 16 aktywnych rozdziałów została
powiązana z audytami; zakończono kontrolę aktywnego skryptu MT.
Nie jest to osobny audyt całego archiwum legacy ani potwierdzenie
pełnego pokrycia jego historycznej treści i etykiet: manifest
catalog/logic_model_migration.json nadal opisuje ten odrębny zakres
jako wymagający audytu semantycznego. Nie zmieniano źródeł książki
ani manifestu migracji.
