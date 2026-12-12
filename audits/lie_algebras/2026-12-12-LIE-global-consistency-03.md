# LIE — globalny audyt spójności, partia 3 (12.12.2026)

LIE-owner; wejście: 1916ba7760bdda9387e098d6ab6a3029d80a9288, kandydat lie-current-base-integration-2026-12-12. Bez modyfikacji ITER6, cudzych skryptów i historycznych szkiców. Kontrola celowana notacji między rozdziałami, a nie ponowny pełny audyt dowodów.

## Uzgodnienia

- LIE-01/04–06: rozróżnienie korzenia jako funkcjonału nad K i jego obrazu w przestrzeni euklidesowej; realizacja zachowuje współrzędne wymierne; baza korzeni prostych i korzenie dodatnie zgodne.
- LIE-10/13–17/27: P i P_+ oznaczają kratę wag oraz wagi całkowite dominujące; porządek jest zadany przez nieujemne całkowite kombinacje prostych korzeni. Q, Q_+ w LIE-17/25/27 oznaczają odpowiednie kratę i monoid, w kontekście ustalonej realizacji. LIE-13: charakter o skończonym nośniku w Z[P]; LIE-27: funkcja o nośniku ograniczonym przez skończenie wiele zbiorów lambda-Q_+, więc szerszy zakres, nie powtórzenie definicji bez celu. 
- LIE-03/05/14–15/27: forma Killinga kappa; realna forma na wagach w LIE-15 ma macierz B^{-1} dla B=(kappa(h_i,h_j)), zgodną z realizacją LIE-05; żadnego niezależnego skalowania składników prostych. C_kappa w LIE-15 i centralny element z LIE-27 są zgodne.
- LIE-19/20: d^n, Z^n, B^n i H^n zgodne, z uwzględnieniem charakterystyki dwa; omega_{s+i b}=omega_s+d^1b. LIE-18/24/26: filtracja PBW i algebra z gradacją nie są tym samym; gradacja przez monoid obejmuje gradację przez grupę Z algebry pętli.
- LIE-25: symbol Delta wcześniej oznaczał wszystkie korzenie, w LIE-01–17 i 27 bazę korzeni prostych. Wprowadzono Phi_A i odpowiednie oznaczenia pochodne, pozostawiając Phi dla odrębnego skończonego układu euklidesowego. Wszystkie 57 wystąpień Delta w LIE-25 odczytano i zastąpiono; Phi_A przed zmianą nie występowało, nie ma kolizji z Phi. LIE-26 nie używa Delta w znaczeniu z LIE-25.

## Korekty i pojedyncza lokalna rewalidacja

| LIE | Poprzedni blob | Nowy blob |
|---|---|---|
| 01 | 00d7ba943406312085218c36b25ec1664bbd7e42 | 67d72215e00f3b20eb84e56bc9b530651f6e9a57 |
| 11 | ab1b8c40a567909761e6b49e047a42855256b172 | d857b0f34f2259558fa5a276860abfcf42b1d6c9 |
| 18 | 47ff1fb6b1085edadd1e1f0cb5ef1ef5d5632cc0 | fe366bde780acb9b448878e23cdd3d9ea81e81a4 |
| 25 | 45206999fc0467563a087f220a2477f1e446fbfc | 58218f1317b6a8fbbb79b113be6a83e4b5675c12 |

LIE-01:149 — termin suma zbiorów; argument o hiperpłaszczyznach identyczny. Dotychczasowy dowód kompletności R3/S3 pozostaje w 2026-12-09-LIE-01-r3-s3-revalidation.md (b7c0d58b4fd43c8f4153a76b6f66a038e907389a -> 00d7ba943406312085218c36b25ec1664bbd7e42), dowody E3/DG-01 i historyczne reviewed_blob zachowane.

LIE-11 — konieczne uzgodnienie normalizacji w tekście ciągłym, bez nowego numerowanego przykładu: dla standardowej bazy (h,e,f), zgodnie z LIE-03, macierz Killinga ma niezerowe wpisy 8 na h,h i 4 na e,f oraz f,e. Baza sprzężona jest (h/8,f/4,e/4). Z EF-FE=H wynika C_kappa=(H^2+2H+4FE)/8. W LIE-05 operator C=8C_kappa. Typy, ciało, reprezentacja i konwencje jawne; trzy odsyłacze wskazują istniejące wcześniejsze wyniki LIE-03/05. Nie zmieniono sformułowań ani dowodów Whiteheada i Weyla ani danych przykładów.

LIE-18:157 — nazwa algebr z gradacją i jedynką, bez zmiany tezy PBW ani dowodu.

LIE-25: renaming Delta -> Phi_A, Delta^+/- -> Phi_A^+/-, Delta_re/im -> Phi_{A,re/im}; zachowane wszystkie etykiety, formuły po odwrotnym podstawieniu oraz zakres definicji. Odczyt zmienionej definicji oraz 57 wystąpień, w tym rozkład, dodatnie/ujemne, rzeczywiste/urojone, działanie Weyla i przypadek skończony. Nie zmienia się obiekt matematyczny.

Bezpośredni ponowny odczyt 4 nowych blobów i porównanie odwracalności 4/4: po usunięciu wyłącznie powyższych zmian uzyskano dokładnie poprzednie źródła. Etykiety 4/4 identyczne; odsyłacze identyczne poza trzema wcześniejszymi celami w dopisku LIE-11. Jednorazowa lokalna rewalidacja zmienionego zakresu, bez powtarzania odebranych 2+1, 1+1, E3, DG-01 ani rachunków przykładów. R3/S3 zmienionego zakresu zachowane. Nie uznawano poprawności całej Biblioteki na podstawie tej kontroli.

Manifest: przed modyfikacją sprawdzono SHA-256 i długość UTF-8 4/4 rzeczywistych źródeł; po zmianie przeliczono oba pola. Zachowano pozostałe wpisy. Inwentaryzacja i M/E: bieżące bloby kandydata, dowody materialne, stare reviewed_blob i raporty formalne zachowane; aktualne CI/PDF/resolver otwarte. Rejestr kanoniczny: CI/PDF czterech zmienionych rozdziałów stale, poprzednie rekordy PASS zachowane w historii. Pozostałe historyczne lokalne wpisy bez zmian; cały końcowy PDF wymaga nowego przebiegu. Wszystkie wpisy innych książek w czterech rejestrach identyczne przed/po.

## Pozostałe granice

Nie jest to pełny semantyczny audyt wszystkich niejawnych zależności między skryptami. Dotychczasowe jawne odsyłacze i ich kolejność udokumentowane w partii 2. Następnie: kontrola końcowa duplikatów i niejawnych zależności, szczególnie LIE-07/24/25 oraz LIE-15/27, aktualne standardy językowe na wszystkich 27 źródłach, produkcyjny resolver, globalne CI/PDF i uzgodnienie centralne blokad. Nie nadawano globalnego PASS.
