# DG4-13 — przygotowanie, część 1 (2026-12-20)

Właściciel: kontynuacja DG/TD, wyłączny zakres DG4-13.
Podstawa: `5e30df69ed4f1645b1edabd2091d70824ae6a7ac`; integracja: `0693609646d7c34e9ab8f046c80da780c673e14f`.
[Rozpoznanie P0](DG4-13-15-rozpoznanie.md).
Źródło: [DG4-13-nierownosci-adjunkcji-i-klasy-podstawowe.tex](DG4-13-nierownosci-adjunkcji-i-klasy-podstawowe.tex), blob `ebe5fe2b5e17ae97d951f0b4f2f689ffd9e77b2d`.

Przygotowano sekcje 1–2 (343 wiersze wraz z 6 jednostkami formalnymi i 4 dowodami). Definicja zgodności, konstrukcja polarnego wyboru J wraz z gładkością pierwiastka i homotopią, klasa kanoniczna i niezależność od zgodnego J, dostosowanie J do powierzchni, adjunkcja z dowodem przez rozkład normalny i Chern/Euler, wniosek dla sfery wyjątkowej. Jednostki:
- `def:dg4-adj-compatible`
- `lem:dg4-adj-compatible`
- `def:dg4-adj-canonical`
- `lem:dg4-adj-adapted`
- `thm:dg4-adj-formula`
- `cor:dg4-adj-exceptional`

Konstrukcja dostosowanego J służy wyłącznie dowodowi czterowymiarowemu; przyszły GSK jest właścicielem ogólnej teorii. ALG-06 zachowuje adjunkcję algebraiczną. Nie dodano nowych przykładowych jednostek. Kontrola statyczna źródła: 7 unikatowych etykiet, 4/4 lokalnych i 6/6 kwalifikowanych wystąpień odsyłaczy (TOP-11 i ALG-06) z istniejącymi celami. Zgodność lokalnych środowisk; bez produkcyjnego resolvera. Nie uruchomiono CI/PDF, nie przeprowadzono audytów ani nie nadano formalnych statusów. Źródło nieaktywne.

Następnie część 2: klasy podstawowe i nierówność SW z dokładnymi założeniami, następnie minimalny rodzaj z wykorzystaniem istniejących danych K3/E(n). Potem jedna pełna runda naprawcza, wspólny E3/DG-01 oraz wspólny S3/R3 zgodnie ze skróconą procedurą.
