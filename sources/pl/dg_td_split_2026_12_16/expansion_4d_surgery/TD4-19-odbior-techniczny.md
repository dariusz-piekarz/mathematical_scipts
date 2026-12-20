# TD4-19 — izolowany odbiór techniczny (2026-12-20)

## Podstawa i zakres

- Podstawa odbioru: `ce60c86c2dc980b5758fe50c5446977585141d70`; podstawa integracji: `0d788a0691494bf2519c54a3ed2b6f51af823932`.
- Delta 27 commitów obejmuje ilustracje, testy aplikacji, audyt HA-19 i rozdziały niezwiązane z przypiętymi wejściami TD4-19; nie zmienia źródła, 13 przypiętych zależności, masterów DG/LA, katalogu książek, listingu, planu DG/TD ani raportu S3/R3.
- Przed korektą: `e38f1bf8c1e8d7a4a7a2d59f8a703d0e18727d47` (lokalny DK-01); po korekcie: `8fe92a0e9ff4e5e968c69604f1cc6415b3f3669d`.
- Trzy korekty wyłącznie językowo-składowe: w opisie diagramu kropkowanego oraz w twierdzeniu o charakterystyce Eulera skrócono konstrukcję „w sensie Definicji” do „z Definicji” (w drugim miejscu również „Jeżeli” do „Jeśli”); przeformułowano zdanie wprowadzające konwencję trisekcji niezrównoważonych, zachowując autorów, tytuł, numer arXiv i numer definicji. Równe znaczenie, niezmienione wzory, dowody, etykiety, odsyłacze oraz liczby jednostek. Cztery przepełnienia wierszy pierwszego przebiegu (0,26906; 4,07741; 21,1279; 2,56671 pt) usunięto. Historyczne świadectwa naprawcze, E3/DG-01 i DK-01 pozostają w mocy; bez ponawiania matematyki.
- Izolowany podgląd rozdziału korzysta z aktualnej preambuły DG, kanonicznego bloku listings, drukowego zastępstwa atlasref z LA i roboczej numeracji 19. Nie ma jeszcze aktywnego mastera TD4.

## Wynik

| Kontrola | Wynik |
|---|---|
| Przypięte źródła zależności | 13/13 zgodne |
| Etykiety AUX | 48/48 |
| Lokalne wystąpienia ref | 68/68 |
| Kwalifikowane wystąpienia atlasref | 19/19 źródłowo (15 różnych celów, wszystkie w katalogu) |
| latexmk | PASS, jeden końcowy przebieg pdflatex po korekcie; AUX stabilny |
| PDF | 22 strony A4, 357531 bajtów, 22/22 stron z tekstem |
| Log końcowy | 0 przepełnień, niezdefiniowanych odsyłaczy i błędów; 0 Underfull hbox |
| Układ | przegląd miniatur 22/22 stron: brak widocznego obcięcia lub nakładania; strona 22 krótsza, zawiera końcowy tekst |

PDF SHA-256: `61a06491d4abdd0b285c540385fec924719eea95c568b94f799df8f3f9f0429a`.

W środowisku roboczym użyto lokalnej konfiguracji wyszukiwania TeX (TEXMF bez wymuszania baz, lokalne TEXFORMATS i TEXFONTMAPS). Nie zmieniano repozytoryjnej preambuły ani instalacji produkcyjnej.

[Powtarzalny skrypt podglądu](preview_td4_19.py) i [wynik maszynowy](TD4-19-preview-receipt.json). PDF i log są wynikami lokalnego wykonania; nie dodano ich jako binariów do repozytorium.

## Granica świadectwa i następny krok

Odbiór izolowany zakończony. Nie oznacza produkcyjnego CI/resolvera, aktywacji ani formalnego statusu E3/DG-01/S3/R3. Drukowe atlasref nie jest resolverem produkcyjnym. TD4-15–19 pozostają w kolejce wspólnej aktywacji; zakończono wyłączny przydział merytoryczny TD4-19. Przed aktywacją rozliczyć pozostałe P0 DG4-13/15, następnie skoordynowany odbiór techniczny aktywowanych rozdziałów i formalizacja rejestrów.
