# Kontrola adaptacji właścicielskiej P2/P3 — 08.12.2026

Migawka ITER6 8dcf503c7e64853c56552f5ec71809f820698bae, 16:15:38 UTC. Odczyt przez API GitHub, bez przejmowania zakresów właścicielskich. Potwierdzono obecność 31570997ee1be0c5e031dd7632bcf434d82e634f oraz instrukcji w AGENTS.md. Pełne drzewo Git (truncated=false) nie zawiera catalog/work_assignments.json. Nie inicjalizować rejestru.

## Stan rzeczywisty

| Skrypt | Ostatni dostępny dowód pracy | Następna rzeczywiście potrzebna partia |
|---|---|---|
| LIE | 6e9f706cca20ac6964f397d29486acff29c25d68; LIE-09 blob 689ff3ea47b3658773453b1d1638d2d2a0877419; 4/4 zmienionych dowodów stabilizacja 2/2, 2/2 przykładów 1+1 i 1/1 zachowany dowód uzgodniony | Sceptyczny odczyt zmienionej teorii, mapa jednostek dla tej partii; nie ponawiać stabilizacji. Potem manifest i technika. |
| DA | 021b5dc6853eb01a3ca0c7a247735f772b8819c0; DA-15 stabilizacja 8/8 2/2 | Przy najbliższym odbiorze DA-13/14 kontrola przypiętych wejść i punkt wznowienia; DA-15 sceptyczny odbiór i przykłady, bez powtarzania stabilizacji. |
| AT | ac27c915cab91806439b3b29863053eb9e0c12b8; AT-32/33 odbiór techniczny i E3, DG-01 AT-33 in_progress | Uzgodnienie macierzy pokrycia AT-33 na istniejących raportach; nie ponawiać 16 dowodów i 5 przykładów; następny nowy zakres według planu właściciela. |

Odczytano trzy pełne plany: docs/pl/PLAN_ALGEBR_LIEGO.md (6fb5a17349b2ae0ec3c2ad8b75484f9e4217e230), docs/pl/plan_rozszerzenia_algebry_rozniczkowej.md (666d2cb0a0d323e0518747ef1a1d6f57e4bb4017), docs/pl/plan_rozszerzenia_topologii_algebraicznej.md (c57a22375e68df61ffd2fbf291dfaf3ea48e0497). Nie znaleziono w nich jawnych odwołań do nowych narzędzi audit_unit_*, audit_resume, audit_coverage_gate, audit_registry_view, audit_evidence_preservation ani pól review_id/owner_id. Dotychczasowe przydziały opisowe nie zastępują pełnej deklaracji do P3. Nie jest to dowód, że narzędzia nie były używane w nieopublikowanych sesjach lub gałęziach.

P1 wykonawczy odebrany centralnie (CI 48097497058, zgodnie z raportem P3-inventory-01). P2 właścicielski 0/3 potwierdzonych; deklaracje P3 0/3 w wymaganej postaci. P4 otwarty. Brak commitów po aktualizacji AGENTS.md na sprawdzanej migawce; nie kwalifikować tego jako uchybienia właścicieli.

## Dowód wymagany przy naturalnym wznowieniu

Właściciel dokumentuje w istniejącym planie/raporcie trwały identyfikator, faktyczny zakres ścieżek (w tym szkice i odroczenia), etap, źródłowy commit i bloby, wykonane narzędzia lub brak dostępu, mapę jednostek i zależności w potrzebnym zakresie, zachowane historyczne dowody, punkt wznowienia i koszt/ograniczenia. Nie fabrykować wcześniejszych review_id ani nowych odczytów. Przy braku pełnych wejść bramki zachować starszą procedurę. Centralna kontrola ocenia raport, nie nadaje statusów matematycznych.

Bez zmian TeX, planów lokalnych, formalnych rejestrów i CI; nie zlecano dodatkowych przebiegów. Nie wysyłano poleceń do odrębnych czatów — AGENTS.md jest istniejącym kanałem instrukcji.
