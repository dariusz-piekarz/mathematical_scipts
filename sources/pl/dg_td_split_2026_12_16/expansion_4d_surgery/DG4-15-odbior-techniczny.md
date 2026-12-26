# DG4-15 — izolowany odbiór techniczny

21.12.2026. Baza odczytu `2b27aff13801c5737b9b28a6705e92f7af2ce15d`, baza integracji `2b27aff13801c5737b9b28a6705e92f7af2ce15d`. Blob odbierany `2ec3033a1a1b354fd6527549a392b4351e7e6489`, identyczny z DK-01. Nie zmieniano źródła TeX i nie ponawiano żadnego audytu matematycznego.

## Wynik

- Izolowana kompilacja latexmk/pdflatex z aktualną preambułą DG, kanonicznym blokiem listingów i drukowym fallbackiem atlasref z AL: PASS. Numer 15 jest numerem roboczego podglądu, nie aktywacji.
- PDF: 12 stron A4, 284434 bajty; 12/12 stron z tekstem; SHA-256 `092c357ddccf0ab5b5050217c1c6b6f9eb2bb688375312f604e78913bb55e991`. Wszystkie strony wyrenderowano do PNG i sprawdzono w zestawieniu 3×4. Brak widocznych przepełnień, obcięcia, pustych stron i nakładających się elementów. Tekst i wzory zgodne z układem preambuły; zwykłe przejścia dowodów na kolejny arkusz.
- AUX: 18/18 etykiet jednoznacznych. 15/15 lokalnych wystąpień odsyłaczy i 30/30 kwalifikowanych wystąpień sprawdzonych źródłowo (26 różnych celów; 7 katalogowych wystąpień i 23 wystąpienia do roboczych DG4-13/TD4-16/17). Nie jest to produkcyjny resolver.
- 8/8 przypiętych źródeł zależnych zgodnych; preambuła, AL, katalog i listing przypięte w recepcie. Kontrola identyczności kanonicznego bloku listings z blokiem mastera DG PASS; nie wykonano globalnego sync_code_listings --check w pełnym checkout.
- Końcowy log: brak błędów, niezdefiniowanych odsyłaczy, powielonych etykiet, brakujących znaków i przepełnień. Jedno nieblokujące ostrzeżenie underfull hbox (badness 1231, wiersze 311–318); strona 4 sprawdzona wizualnie, bez potrzeby modyfikacji.
- Ponownie wykorzystano sprawdzoną lokalną konfigurację TEXMF/TEXFORMATS/TEXFONTMAPS z poprzedniego DG4-13; rzeczywiste pliki formatu i mapy fontów w FLS. Bez zmian wspólnej preambuły lub produkcyjnych makr.
- [Przepis](preview_dg4_15.py) i [dowód maszynowy](DG4-15-preview-receipt.json) obejmują hash źródła, PDF, log, AUX i FLS. PDF powstał z prawdziwego źródła bez modyfikowania wzorów i bez zastępowania treści.

## Granica świadectwa i przekazanie

Lokalne audyty naprawczy, E3/DG-01 i DK-01 oraz izolowany odbiór techniczny zakończone. Zwalniamy wyłączny przydział merytoryczny DG4-15. DG4-13/15 i TD4-15–19 w kolejce wspólnej aktywacji P0. Rozdział nieaktywny, bez formalizacji produkcyjnych rejestrów i bez produkcyjnego CI/resolvera. Nie powtarzać odebranych audytów ani izolowanej kompilacji na niezmienionych wejściach. Następnie uzgodnienie gotowych P0, spójność katalogu i routingu, skoordynowana aktywacja oraz centralny odbiór techniczny/formalny.
