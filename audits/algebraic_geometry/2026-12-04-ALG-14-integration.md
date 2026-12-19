# ALG-14 — odbiór samodzielnego PDF i integracja

04.12.2026. Procedura 2+1 zmienionego zakresu 3/3 na blobie ab1ff035211aaa78c3aa1112b163e39969a8ebaa, pokrycie historyczne 2+1 pozostałego materiału zachowane (2026-11-29-ALG-14-draft.md, 2026-12-04-ALG-14-merge-confirmation.md). Nie powtarzano audytów niezmienionego materiału.

## Odbiór techniczny szkicu

CI 47366476636 SUCCESS, bramka 47366476279 SUCCESS, commit db51729d8edb5262531aef99c5175ffaf8b4296e. Pobrano artefakt 15857346046 (ZIP 589070 bajtów), PDF 587657 bajtów, log 41047 bajtów. Wyrenderowano i obejrzano wszystkie 42 strony na siedmiu arkuszach kontaktowych po 6 stron. Brak widocznych kolizji, obciętych wzorów i pustych stron. Ekstrakcja: 133 adnotacje linkowe, 0 bloków tekstu poza stroną, 0 znaków zastępczych U+FFFD i nierozwiązanych ??; log bez Overfull/Underfull, LaTeX Warning, Package Warning, Missing character, Undefined control sequence i nierozwiązanych odsyłaczy. Odbiór samodzielnego PDF PASS, nie jest odbiorem pełnego tomu ani wszystkich odsyłaczy między książkami.

## Integracja

Commit 0dd8dccd74cf39e42471c5ebe62bf8a052de9bec: przeniesiono drafts/pl/algebraic_geometry/14-kohomologia-snopow.tex → chapters/pl/algebraic_geometry/14-kohomologia-snopow.tex bez modyfikacji blobu. Zachowano wszystkie 69 etykiet, 131 lokalnych odsyłaczy, 35 dowodów, 14 przykładów, 11 sekcji. Dodano rozdział do entrypointu tomu II i catalog/books.json, zaktualizowano dedykowany workflow rozdziału oraz test grafu o osiem jednoznacznych odsyłaczy, po jednym do każdego rozdziału zależności. Tom I i monolit bez zmian. Generator manifestów nie obsługuje ALG, więc nie dodawano sztucznego manifestu. Historyczny szkic zachowany w Git pod commit db51729d8edb5262531aef99c5175ffaf8b4296e. 

W tym commicie przeniesiono rekord DG-01 ze szkiców do aktywnego zakresu, dodano rekord E2 i centralny rejestr, uzupełniono brakującą inwentaryzację tomu II i plan lokalny. Status E2/M in_progress oznacza oczekiwanie na odbiór zintegrowanego CI/PDF, nie nową usterkę matematyczną. Oczekujące: wyniki CI zintegrowanego tomu II, globalne testy ALG, bramka i Atlas, kontrola wizualna ALG-14 w pełnym PDF tomu, formalny odbiór DG-01 i E3 oraz aktualizacja rejestrów na podstawie tych wyników. Następnie ALG-01–10: każdy przebieg obejmuje DG-01 oraz E3.
