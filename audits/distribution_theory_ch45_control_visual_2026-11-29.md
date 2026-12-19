# DT-45 — audyt matematyczny, strukturalny i wizualny (2026-11-29)

## Zakres i wersja
- Zweryfikowany commit: 5712fbc5346c2406e5fc9a538f6e8a539a9f73ed.
- DT-45: chapters/pl/distribution_theory/45-transformaty-riesza.tex, blob a80094278acdd8cdf236431dde24a18a13edd409, 1114 wierszy, 22 etykiety, 9 podrozdziałów, 16 dowodów, 18 różnych zwykłych odsyłaczy.
- DT-46: chapters/pl/distribution_theory/46-rozklad-i-teoria-calderona-zygmunda.tex, blob 3c20ab1770e59f1fb003c6ccfb4aa1a3d5e68a9c; nowe zastosowania w dwóch końcowych podrozdziałach: 303 wiersze, 5 etykiet, 5 dowodów.
- Zachowano pięć etykiet przeniesionych z DT-43 oraz pięć odpowiadających im aliasów. Nie ma zwykłych odsyłaczy z DT-45 do późniejszego DT-46.

## Kontrola matematyczna
Sprawdzono normalizację jądra Riesza przez całkę Gaussa i funkcję gamma, znaki symboli i pochodnych, samosprzężoność oraz maksymalną dziedzinę pierwiastka laplasjanu, kowariancję, izometrię wektorową i sprzężenie, charakterystykę Fouriera pól bezwirowych i bezdywergencjalnych, rozkład ortogonalny, domknięcie gradientów oraz przykład dotyczący niskich częstotliwości. Sprawdzono również symbol projekcji Leraya, konstrukcję potencjału po odjęciu wartości testu w zerze, jednoznaczność modulo stałe, oszacowania i tożsamości energetyczne dla układu Stokesa z dodatnim parametrem. W zastosowaniach DT-46 sprawdzono hipotezy dotyczące jądra, zbieżność obcięć, zgodność rozszerzeń, kontrprzykłady końcowe, charakterystykę obrazów rzutów w Lp i oszacowanie Hessego.
Nie stwierdzono błędu wymagającego poprawki w sprawdzonym zakresie. Własności Lp pozostają w DT-46, aby zachować kolejność zależności.

## CI
- Run 46264950917: success; log artefaktu potwierdza 38/38 plików regresyjnych. Kompilacja AF i DT, ponowna kompilacja AF i diagnostyka końcowa — success.
- Run 46264950916: terminologia — success.
- Run 46264950918: aplikacja — success.
- Sprawdzono logi LaTeX AF oraz DT: brak niezdefiniowanych odsyłaczy, powielonych etykiet, komunikatów o brakujących znakach, overfull hbox i powielonych identyfikatorach miejsc docelowych w zakresie wzorca diagnostycznego CI.

## PDF
Artefakt 15311996128, książka DT: 299 stron. Wyrenderowano i obejrzano strony 217–228 (DT-45, łącznie ze stronami dzielonymi z sąsiednimi sekcjami) i 257–259 (nowe zastosowania DT-46). Nie stwierdzono widocznych kolizji, ucięć wzorów, przekroczeń marginesów ani błędnego podziału sekcji. Ocena układu całych stron, nie kontrola każdego glifu w powiększeniu.

## Wniosek
DT-45 domknięty w zaplanowanym zakresie dla wymienionej wersji; zastosowania Lp zweryfikowane razem z DT-46. Audyt kontrolny przeprowadzono w tej samej sesji; nie jest to recenzja przez niezależnego recenzenta. Status katalogowy zachowuje dotychczasową taksonomię. Nie zmieniano źródeł matematycznych po zweryfikowanej kompilacji. Kolejny etap: DT-47 — wydzielenie maksymalnych obcięć i zbieżności głównych wartości, z zachowaniem kolejności zależności.
