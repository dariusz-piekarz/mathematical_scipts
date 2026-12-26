# DA-02 — integracja, 07.12.2026

Odbiór matematyczny: teoria 2+1 (6/6), przykłady 1+1 (6/6), na blobie 70b4f9096006590df3196ad5151792cabf5f5bb6. Raporty DA-02: stabilization-01-examples, stabilization-02-skeptical-examples, skeptical-theory. Nie zmieniono treści nowego rozdziału. DA-01 zachowany na aktualnym blobie, bez ponawiania audytu.

Preflight: https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/47917967702 — krok skanu zakończony sukcesem, 2279 aktywnych plików tekstowych, 106 trafień starych ścieżek, 0 jawnych kwalifikowanych odsyłaczy DA-02–08, 18 trafień numerów. Uwzględniono 17 plików testowych, dwa odsyłacze opisowe AA-25, rejestry i katalog. Historyczne raporty nieprzepisywane.

Migracja: 7/7 źródeł przeniesionych z identycznym blobem, 182 etykiety zachowane. Dodano 182 aliasy DA i 182 bezpośrednie aliasy AA-44–50, bez łańcuchów; 11 aliasów importu AA- dla DA-02. 9 rozdziałów, 222 etykiety. Manifest DA na podstawie zweryfikowanego SHA256 i rozmiaru, manifest AA po dwóch zmianach numerów. Import AA- w książce i preambule, kolejność kompilacji AA/TG/DA w wielokrotnym cyklu. Generator fragmentów odróżnia literalny prefiks importu od etykiety źródłowej; dodano regresję dla DA-02 osobno i z AA-09. W rejestrach zaktualizowano 12 bieżących kluczy ścieżek zależności; historyczne dowody pozostawiono.

AA-25: 24a57daf52e8eaaf41455a461b831ef366dc28f6 -> ebe32d859d5edbd97fec65bb2d9ab9623740fba6; wyłącznie DA-08 -> DA-09 w dwóch miejscach. Poprzedni odbiór merytoryczny zachowany, techniczna rewalidacja otwarta. Rejestry nowego DA-02 zawierają dowody merytoryczne, ale nie formalny E3/DG-01.

Pozostało: aktualne CI kompilacji i testów, resolver i generator, kontrola PDF, formalny odbiór i ewentualne wycofanie szkicu. Globalny audyt całego DA po zakończeniu uzgodnionego materiału.

## Odbiór techniczny — kontrola po integracji

- CI 47919839902: PASS, kontrola po migracji. CI 47919839566: FAIL przed kompilacją (3730 testów, 1 niepowodzenie). Przyczyną było nieuwzględnienie jawnego importu AA- przez test integralności; 12 wystąpień, 11 różnych etykiet potwierdzonych w AA-09/11/12. Poprawka 0ca1b84f539d30bfc11023a2c82f37a609fc1ba2 ogranicza import do aktywnych źródeł AA i odsyłaczy DA.
- CI aplikacji 47919839608: Windows 1420 testów, 8 niepowodzeń, 74 pominięcia; test aktywnych celów TG/DA i regresja generatora DA-02 z importem AA przeszły. Test etykiet równań korzystał ze starych numerów DA-02/03; korekta na DA-03/04 w 274304eabf6ab172d4ecad69ef6e89af136b20b4, trzy pary etykiet sprawdzone w źródłach. Pozostałe niepowodzenia dotyczą globalnych bramek i innych modułów (w tym AT, ALG, LA); reader-ui zakończony timeoutem.
- Ponowne CI: 47921225037 (algebra, manifesty PASS, dalsze kroki otwarte), 47921225086 (regresja podziału), 47921318019 (aplikacja). Wyniki końcowe niepotwierdzone. Nie odebrano PDF; formalne E3/DG-01 pozostają otwarte. Treść DA bez zmian w obu poprawkach; nie ponawiać zakończonego odbioru matematycznego.

## Lokalny odbiór techniczny i formalny DA-02

- CI 47921225037 PASS: manifesty, 3730/3730 testów regresji algebraicznej, kompilacja do stabilizacji plików pomocniczych. Rewizja 0ca1b84f539d30bfc11023a2c82f37a609fc1ba2.
- Artefakt 16104043459: differential_algebra.pdf, 65 stron. Fizyczne strony 12–17 (cały DA-02) wyrenderowane i obejrzane: brak widocznych ucięć i nakładania się treści; końcowy log DA bez ostrzeżeń o niezdefiniowanych odsyłaczach, wielokrotnych etykietach i overfull. Pierwsze przebiegi kompilacji miały przejściowe ostrzeżenia, usunięte po stabilizacji.
- Blob DA-02 70b4f9096006590df3196ad5151792cabf5f5bb6 oraz wszystkie cztery bloby zależności DA-01, AA-09/11/12 zgodne z rejestrami na gałęzi fcf7e31826a80c974fca5e3afb4c46f983e3b866. Regresja generatora DA-02 i celów TG/DA PASS w 47919839608; kontrola po migracji 47919839902 PASS.
- Lokalny odbiór E3/DG-01 spełniony na podstawie zachowanego odbioru 1+1 przykładów i 2+1 teorii, bez ponownego audytu matematycznego. Globalna bramka terminologiczna i pełne testy aplikacji pozostają otwarte (47921318019: Linux FAIL na terminologii, Windows i reader-ui w toku w chwili kontroli); pełna regresja podziału 47921225086 nieodebrana. Nie traktować lokalnego odbioru jako globalnego.
