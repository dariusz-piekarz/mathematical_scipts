# AT — konsolidacja, etap 15: C15, ponowna kontrola grafu i preflight integracji
2026-12-08. Źródła AT 4e8e849ab29aceee25673d1753317ad7c31d219e. Główna gałąź d0a319a964654ebaa42fb8f76ccd1cc5ac21e4d6.

## Skan źródłowy
W czterech partiach odczytano wszystkie 32 pliki rozdziałów. Skan usuwający komentarze po niepoprzedzonym ukośnikiem % i rozpoznający ref/eqref/pageref/autoref/nameref/cref/Cref dał 837 odsyłaczy (bez atlasref, bez rekurencyjnego rozwijania input; nie jest to licznik resolvera). 28 wystąpień wskazuje późniejszą etykietę w tym samym pliku; 13 w środowisku proof. Pozostałe 15 to zapowiedzi, uwagi i przykłady, nie automatycznie krawędzie dowodowe. Rozpoznanie środowisk jest tekstowe, nie pełne parsowanie TeX.

| Rozdział | Odsyłacze w dowodach do późniejszych etykiet w tym samym pliku | Ocena |
|---|---:|---|
| AT-11 | 6 | Klasa Thoma (997,2535,2681,2684) i niezależna konstrukcja skręconego cyklu oraz PL (1468,1473); łańcuch z etapu 9 i rewalidacji 12. |
| AT-12 | 4 | Model przestrzeni dróg (619,687), rachunek komórkowy Hurewicza (684), algebra filtracji malejącej (1024). |
| AT-18 | 1 | Względna aproksymacja transwersalna w dowodzie klasyfikacji kobordyzmów (1647). |
| AT-22 | 1 | Addytywność lokalnego stopnia przez klasę fundamentalną brzegu (185). |
| AT-28 | 1 | Przyjęty ogólny wzór projekcji, nie konsekwencja wymiany obrazów (638). |

Sprawdzono dwa jawnie porównawcze atlasref z DG-18 do AT-19 na blobie 72853541e9f78dbc61faf23bf63bfabe5ce50a1c: lemat Morse'a oraz zgodność homologii Morse'a i singularnej. Nie są używane jako przesłanki geometrycznej części dowodu kołnierzy; zachowano rozróżnienie z C09. W AT-29 dwa cele nieobecne w samym pliku rozdziału są dostarczane przez wspólne źródła: shared/pl/rozdmuchanie_punktu_kohomologia.tex (thm:xvii-blowup, blob 1c9a253d7031c8f84afbd08f44a1e5763ef9bac9) i shared/pl/rozdmuchanie_punktu_normalna.tex (lem:xvii-exceptional, blob 325196761a3ad18a89f0c023f50d3af1b382a335). Właściciele istnieją, nie są brakującymi etykietami. Dodatkowo odczytano shared/pl/slabe_twierdzenie_lefschetza.tex. Nie powtarzano dowodów ani przykładów.

## Graf krytyczny
Zachowano historyczne 71 węzłów i 61 krawędzi. Rozszerzono graf o 18 węzłów i 18 krawędzi wynikających z wcześniejszych raportów C01–C14 (nie utożsamiano porównań z przesłankami). DFS i porządek topologiczny: 89/89 węzłów, 79 krawędzi, 0 cykli. Plik audits/algebraic_topology/2026-12-08-AT-critical-proof-dependency-graph-revalidation.json. Wynik dotyczy jawnie wybranego grafu krytycznego, nie dowodzi kompletności wszystkich niejawnych przesłanek ani globalnej acykliczności całej Biblioteki.

## Preflight integracji
Wspólna baza 817bbe478531304b75158c873ba11d7b6de2e711. Porównanie zamrożonych stanów: 53 commity AT i 122 commity głównej gałęzi od wspólnej bazy; 100 ścieżek AT, 73 głównej, 9 wspólnie modyfikowanych. Wspólne: trzy rejestry (example_detail_audit.json, global_detail_audit.json, global_library_inventory.json) oraz ALG-05–10. Nie są to automatycznie konflikty tekstowe. Żadna ścieżka rozdziałów AT nie jest wśród wspólnych modyfikacji. Konieczne zachowanie aktualnej merytoryki ALG i przeniesienie wyłącznie właściwych kwalifikowanych odsyłaczy; rejestry scalić strukturalnie, zachowując pozostałe książki i odbiory. Nie wykonano scalenia ani force-push.

## Status
C15 — odczyt krytycznego grafu i kontrola lokalnych odsyłaczy wprzód PASS w określonym zakresie, punktowa rewalidacja AT-00–31 zachowana 32/32. Poprzedni resolver i globalne CI na identycznych źródłach TeX PASS (48012226132, 48012226095, 48012225988); nie uruchomiono nowych testów. C15 jako pełna bramka pozostaje otwarte: uzgodnienie równoległych commitów, kontrola terminologii na zintegrowanym drzewie, aktualny odbiór wizualny PDF, końcowy resolver i CI po integracji. Iversen — dokładne oznaczenia źródłowe nadal otwarte, Holstein pokrywa użyte twierdzenia. Następnie uzgodnienie 6 źródeł ALG i 3 rejestrów na gałęzi przygotowawczej.
