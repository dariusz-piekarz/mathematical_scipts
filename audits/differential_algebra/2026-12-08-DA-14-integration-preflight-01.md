# DA-14 — preflight własności wyników i integracji

2026-12-08. Punkt kontrolny d1c68d6d35f4beec2030b9205108b89d871e5f79; źródło szkicu 91ce6f379ea10f60b679b69cd49bfe84805edc3e. Teoria 2+1 7/7, przykłady 1+1 3/3 zachowane na identycznym blobie. Sprawdzono cztery zależności w aktualnym drzewie: DA-01,02,10,13 4/4 identyczne z odbiorem. Docelowy plik chapters/pl/differential_algebra/14-rownania-rozniczkowe-czastkowe-w-ujeciu-algebraicznym.tex nie istnieje jeszcze w aktywnym katalogu. Nie zmieniano źródeł.

## Własność wyników

Na migawce f1ac90b97b3e454c8cde9bb8225c982a9bb95f46 sprawdzono drzewo 7022 pozycji (bez obcięcia), manifesty AA, ALG I–III, DA, katalog książek, topic_registry, global_library_inventory i global_detail_audit. W katalogach i tytułach nie znaleziono Dicksona ani wskazania odpowiednika o ideałach jednomianowych. Katalogi nie są pełnym indeksem treści. Uzupełniono wcześniejszą celowaną kontrolę AA-11,13, ALG-01,16, LST-06, DA-10,11,13 o rzeczywiste źródła:

- ALG-00: 5da4153f9802f312fe4c2dc03408e3f5863beace;
- ALG-23: d2d1ce5a8eb8edcaa580bc49705aad5d025a5bc9;
- AA-22: bdc116b28c4518d16167e295ef5fd15c055cdb9d;
- LST-28: 5df4256e45e73006a5e9f47b78e6a26138d1ad79;
- LST-04: 43bda2580d92a7ce782507ae1f3b63c07c4d7a7a;
- rozdział 05 geometrii różniczkowej i topologii: e1ef1364b070613912267ef40398eb7b70302935.

W tych sześciu plikach brak trafień Dickson, antyłańcuch, parami nieporównywalne, porządek współrzędnościowy, ideały jednomianowe, dobry quasi-porządek i podciąg niemalejący (wyszukiwanie tekstowe, nie pełne semantyczne odczytanie). LST-06 zawiera definicję antyłańcucha, nie wskazany lemat. DA-10 i DA-13 pozostają właścicielami wyników dla jednej derywacji; DA-14 rozwija przypadek wielu komutujących derywacji, a nie powiela ich w tym samym zakresie. Wstępny właściciel lematu Dicksona: DA-14, bez formalnego zatwierdzenia. Wyszukiwanie GitHub na gałęzi domyślnej nie zastępuje pełnego wyszukania po aktywnych i archiwalnych źródłach ITER6. Nie odnotowano pełnej kontroli tych źródeł, dlatego bramka własności pozostaje otwarta zgodnie z AGENTS.md.

## Odbiór DA-13

Run 48085685676 (marker cdc8df2368269c4d6879798cb7042fd9a608bfe9), job 147545408573: queued, conclusion null; 0 artefaktów. Potwierdzono przez API przebiegu, listę zadań i artefaktów. Brak podstaw do formalnego E3/DG-01 lub odbioru PDF DA-13. Nie zlecano duplikatu CI.

## Przygotowanie integracji

Entry point books/pl/differential_algebra.tex ma 13 rozdziałów i kończy się po DA-13. Po domknięciu obu bramek: zachować odebrany blob szkicu, skopiować go jako DA-14 bez renumeracji 01–13, dodać input przed end{document}, ewentualnie wyłącznie skrócony bieżący nagłówek analogiczny do DA-13 (pełny tytuł i TOC bez zmian). Następnie uzgodnić catalog/books.json, catalog/differential_algebra_manifest.json, catalog/global_detail_audit.json, catalog/example_detail_audit.json, catalog/global_library_inventory.json oraz catalog/audit_registry.json; sprawdzić etykiety, jawne i lokalne niejawne zależności, brak konfliktów i ważność dowodów odbioru. Formalne statusy po udanym zakresie CI i oględzinach PDF. Znacznik CI oddzielnym commitem zgodnie z AGENTS.md i instrukcją żądań. Nie uruchamiać teraz dodatkowego CI. Nie zmieniano aktywnego skryptu ani rejestrów formalnych.

Stan: przygotowanie integracyjne częściowe, aktywacja zablokowana do pełnego sprawdzenia własności i zakończenia DA-13. Kolejny krok: pełne wyszukanie własności po źródłach przypiętego drzewa oraz kontrola istniejącego przebiegu DA-13, bez powtarzania odebranych audytów.
