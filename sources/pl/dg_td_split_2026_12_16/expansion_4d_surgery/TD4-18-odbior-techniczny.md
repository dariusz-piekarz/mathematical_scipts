# TD4-18 — izolowany odbiór techniczny (2026-12-19)

## Podstawa i zakres

- Podstawa odbioru: `c5f99f45221734840abb6615466e2f8c20e1363c`; podstawa integracji: `f50bf3ff81864e34d5aa964d5f77e29e688c2e6b`.
- Delta między nimi dotyczy AZ1-42, ogólnych rejestrów i planu AZ1; nie zmienia źródła, 25 przypiętych zależności, masterów DG/LA, katalogu książek, listingu ani planu DG/TD. Nie powtarzano matematyki lub globalnych testów.
- Przed korektą: `f0f015044c3c36c27ac08b4b708ea46bb6248d6a` (lokalny DK-01); po korekcie: `016bfea1b6cdb8cbf23b754921d6d292607eac24`.
- Jedyna zmiana źródła: tytuł stwierdzenia `st:td4-gluck-boundary`, „Działanie mapy Glucka na brzegu” → „Działanie na brzegu”. Usuwa jedno przepełnienie nagłówka (5,76378 pt); treść, dowód, etykieta i pozostałe bajty tekstu bez zmian. Zachowane historyczne świadectwa naprawcze, E3/DG-01 i DK-01.
- Izolowany podgląd rozdziału korzysta z aktualnej preambuły DG, kanonicznego bloku listings, drukowego zastępstwa atlasref z LA i roboczej numeracji 18. Nie ma jeszcze aktywnego mastera TD4.

## Wynik

| Kontrola | Wynik |
|---|---|
| Przypięte źródła zależności | 25/25 zgodne |
| Etykiety AUX | 26/26 jednoznaczne |
| Lokalne wystąpienia ref | 39/39 |
| Kwalifikowane wystąpienia atlasref | 18/18 źródłowo (17 różnych celów; 1 roboczy TD4-17) |
| latexmk | PASS, dwa przebiegi pdflatex po korekcie |
| PDF | 13 stron A4, 282468 bajtów, wszystkie strony z tekstem |
| Log końcowy | 0 przepełnień, niezdefiniowanych odsyłaczy i błędów; 3 nieblokujące Underfull hbox |
| Układ | przegląd miniatur 13/13 stron: brak widocznego obcięcia; strona 13 krótka, zawiera końcowy tekst |

PDF SHA-256: `c697e97f832972c1456bf33cdcb92ef393c1a25b5a2a09ac8004ed0a6edd25dd`.

W środowisku roboczym skorygowano lokalną konfigurację wyszukiwania TeX (brak cache ls-R; TEXMF bez wymuszania baz, lokalne TEXFORMATS i TEXFONTMAPS). Nie zmieniano repozytoryjnej preambuły ani instalacji produkcyjnej.

[Powtarzalny skrypt podglądu](preview_td4_18.py) i [wynik maszynowy](TD4-18-preview-receipt.json). PDF i log są wynikami lokalnego wykonania; nie dodano ich jako binariów do repozytorium.

## Granica świadectwa i następny krok

Odbiór izolowany zakończony. Nie oznacza produkcyjnego CI/resolvera, aktywacji ani formalnego statusu E3/DG-01/S3/R3. Drukowe atlasref nie jest resolverem produkcyjnym. TD4-15–18 pozostają w kolejce wspólnej aktywacji. Zwolniono wyłączny przydział merytoryczny TD4-18. Następnie TD4-19 (P0) — rozpoznanie trisekcji, diagramów i zamkniętej teorii Kirby’ego. Przed aktywacją rozliczyć także pozostałe P0 DG4-13/15.
