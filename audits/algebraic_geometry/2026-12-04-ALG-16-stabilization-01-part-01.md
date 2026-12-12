# ALG-16 — pierwszy odczyt stabilizacyjny, część 1 (sekcje 1–4)

Data: 2026-12-04. Szkic: drafts/pl/algebraic_geometry/16-proj-wielomian-hilberta-zanurzenia-rzutowe.tex.

## Zakres
Odczyt od początku do sekcji „Funkcja i wielomian Hilberta” (bez tej sekcji): 9 dowodów, 4 przykłady, definicje i argumenty poza blokami proof.

- Jednorodne ideały pierwsze: kryterium potęgowe, dodawanie w jednorodnej składowej, pierwszość przez najniższe niezerowe składowe, odwrotność korespondencji.
- Mapy afiniczne: stopnie w lokalizacji, surjektywność i injektywność także dla dzielników zera, zgodność na potrójnych przecięciach, zgodność topologii.
- Snopy modułów: lokalizacje modułowe, dokładność, skręcenia przy jednostce stopnia jeden. Sprawdzone obie mapy ważonego Proj i nieizomorficzność mnożenia skręceń w punkcie u=0.
- Veronese: pokrycie potęgami, zgodność pierścieni i modułów stopnia zero, generowanie przez jednomiany.
- Ilorazy i nasycenie: lokalny opis zamkniętego zanurzenia, argument z wykładnikami, odtwarzanie snopa ideałów, jednoznaczność reprezentanta nasyconego; rachunki podwójnego punktu i stożkowej także w charakterystyce 2.

## Poprawki
Commit 18dc687f36c6a1fc0eeec16eaf10b703a97718a2, blob 535b8fe16fe64e68400565883951f2e9b29b2e14 (poprzedni eff96956ba17471d168c7eb3ba675a0e4fd24923).
Osiem lokalnych zmian: jawne uzasadnienie jednorodnego ideału, odsyłacze do sklejania i afinicznej równoważności modułów ze snopami, jawna odwrotność mapy tensorowej dla skręcenia modułu, identyfikacja przeciwobrazu mapy przy ilorazie, dwie korekty redakcyjne. Bez nowych przykładów i bez zmian pozostałych sekcji.

Sprawdzone cele kwalifikowanych odsyłaczy:
- ALG-05: sec:ga5-proj, blob 31c01e9178116a826a6de1d2e0eb320848a69197.
- ALG-11: ga:thm:scheme-gluing, blob 93aa8bd601ce0de241ef7d63188e5ee7eb4566fc.
- ALG-13: ga:lem:qc-sections-localization, ga:thm:qc-exact, blob 104fae206491b106ef95928a1fb2da6f3437c015.

## Wniosek
Nie znaleziono błędnego twierdzenia ani błędnego wyniku przykładu w tym zakresie. Odczyt zawierał poprawki uszczegóławiające, więc nie jest czystym przejściem. Stabilizacja całego rozdziału 0/2. Kolejny zakres: sekcje 5–8. Nie kompilowano i nie integrowano rozdziału; formalne E3/DG-01 pozostają otwarte.
