# TD4-17 — przygotowanie, część 2 (18.12.2026)

- Właściciel: kontynuacja DG/TD, wyłączny zakres przygotowania TD4-17.
- Baza zapisu: `eea2b8d5316f88dc02b7b42171a379960f95b68a`. Punkt wznowienia części 1: `d1af0ef9a6b0719f4574037d625538c28043e74b`. Porównanie delty przed zapisem: tylko HA-04/05/06, AZ1-40 i ich rejestry, bez zmian źródeł TD4-17, jego planu i zależności.
- Źródło nieaktywne: `sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/TD4-17-rozwloknienia-lefschetza-monodromia-i-powierzchnie-eliptyczne.tex`.
- Przed: `0bbb92c12aafde9e29d1db6bb2fadf9a3ed3b412`; po: `5005db88fb3e8314b006f13743378fc9ca4f8b3e`.
- Łącznie 1469 wierszy, 24 jednostki, 15 dowodów, 5 sekcji, 2 przykłady, 25 etykiet. Delta: 743 wiersze, 11 jednostek, 6 dowodów, dwa nowe rozdziały sekcyjne. Treść części 1 zachowana.

## Treść delty

1. Układ wyróżnionych dróg w dysku, wolne generatory, relacja brzegu z kolejnością zgodną z częścią 1, faktoryzacja 1 nad sferą.
2. Ruchy Hurwitza i sprzężenia, formuły cykli po ruchach, przykład macierzowy odróżniający ruch od zwykłej zamiany.
3. Obramowanie włóknowe. Funkcja Morse'a −Re p w zorientowanych mapach kompleksowych, rdzeń rzeczywisty, pole normalne włókna J e_θ i stałe kierunki uchwytu, orientacja poziomicy i stopień −1. Względny model na pasie z bokami bez punktów krytycznych.
4. Model wielu 2-uchwytów nad dyskiem, niezależne poziomy przyczepiania i lokalne sklejenie bloku z dopełnieniem pierścienia; realizacja dowolnego ciągu cykli. Domknięcie nad sferą jest twierdzeniem o istnieniu, bez deklarowania jednoznaczności dowolnych sklejeń w małych rodzajach.
5. Sekcja, identyfikacja normalnej wiązki pionowej, jawna izotopia skrętu brzegowego po zaklejeniu otworu i stopień −k przy orientacji drugiego dysku. Wersja odwrotna przy dodatnim rodzaju używa jawnego wyniku zewnętrznego o jądrze zaklejenia z oznaczonym punktem.

## Źródła i kontrole konstrukcyjne

- Istniejące trzy cele z części 1 zachowane. Dodano DG-18::thm:uchwyt-morse-17, DG-19::thm:slad-chirurgii-18, GW-22::thm:kt-handle-boundary. Wszystkie cele istnieją w przypiętych źródłach rozpoznania. Parser `application/backend/latex_parser.py` (blob `d826d084c226c8391dbc5787a1e196fbb1405c76`) potwierdza prefiks GW dla graph_and_knot_theory; historyczne skróty GT w rozpoznaniu nie są identyfikatorami resolvera.
- D. Auroux, *Mapping class group factorizations and symplectic 4-manifolds: Some open problems*, §1, oraz *Symplectic maps to projective spaces and symplectic invariants*, §2 (formuły ruchów Hurwitza, źródłowe porównanie konwencji).
- S. Akbulut, B. Ozbagci, *Lefschetz fibrations on compact Stein surfaces*, Geometry & Topology 5 (2001), s. 321–323: model uchwytowy i znak, zgodność z lokalnym rachunkiem. Bez używania twierdzenia o strukturze Stein.
- R. I. Baykur, M. Korkmaz, N. Monden, *Sections of surface bundles and Lefschetz fibrations*, §2.1: jądro zaklejenia z oznaczonym punktem i wykładnik jako przeciwna liczba samoprzecięcia.
- 28/28 lokalnych odsyłaczy i 6/6 kwalifikowanych etykiet, brak duplikatów, zgodność nawiasów i środowisk, terminologia „rozwłóknienie”. To kontrola przygotowania, nie odbiór matematyczny ani produkcyjny resolver.

## Następny krok

TD4-17, część 3: charakterystyka Eulera i grupa podstawowa (dysk/sfera, bez niejawnego założenia sekcji, kontrola meridianu), przykłady. Potem rozwłóknienia rodzaju jeden, E(n), transformacje logarytmiczne i powierzchnie Dolgacheva. Jeden audyt naprawczy, jeden E3/DG-01 i jeden S3/R3 dopiero po całym rozdziale. Bez aktywacji, formalnych statusów, CI/PDF i resolvera.
