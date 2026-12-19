# AP-08 — uzgodnienie dowodów i pakiet przekazania, partia 06

Szkic 72b2782236bc620e48d81953c375d6c77cf135b7 bez zmian. DK-01 35/35 R3/S3 według raportu partii 05. Nie ponawiano rachunków ani stabilizacji odebranych jednostek.

## Rozliczenie historii ALG
- ALG-04: w blobie f41dfeca18ed712e032b1c87d5374f7d71e3a789 znaleziono tw:noether-norm pod tytułem „Normalizacja Noether, wersja dla ciał nieskończonych”. Porównanie po etykiecie z 0297e509eb297af611eaa138edea18912d4db083: poza tytułem, dopisaniem przypadku n=0 i zmianą odsyłacza na AP-07 argument bez zmian. Raport 2026-12-07-ALG-00-10-registry-reconciliation.md wiąże historyczny odbiór z tym źródłem; raport 2026-12-04-ALG-04-05-DG01-E3-focused-acceptance.md dokumentuje pokrycie. Poprawki kompletności w szkicu (hipotezy, przypadek n=1, współczynnik wiodący) sprawdzono w partiach 03–05. Nie wymaga to ponawiania 2+1 wyłącznie z powodu przeniesienia.
- ALG-01: dwa przykłady „Algebraiczne świadectwo braku punktów” i „Dlaczego powstaje potęga?” są po zamianie makr C,V,I identyczne z 686bffdb8beaa1ced08cef374189c581b526ac1c oraz 6fa971231fe9b9d45089d0d06c5fd6a53dd7e6ae. Raport 2026-12-07-ALG-01-example-acceptance.md wymienia oba w zakresie 13–19 i zapisuje direct_e3_review; rejestr zawiera historyczne E3, formalny odbiór 08.12 (CI 48019529335, PDF 16148608972) i późniejsze obniżenie do E2 z powodu migracji technicznej. Zachować dowody, nie zlecać nowego 1+1. Historyczne 2+1 teorii ALG-01 i odczyty lokalne zapisane w partii 05. Formalny odbiór AP-08 wymaga własnego aktualnego CI/PDF.

## Mapa migracji
Projekt aliasów 2026-12-13-AP-08-alias-proposal-06.json (be4a9be): 18 nowych kluczy (9 AA-22, 8 ALG-01, 1 ALG-04), 1 przekierowanie AA-38::aa:tw:noether-normalization bezpośrednio do AP-08; zero kolizji z c48af4f00dfeea5ff1200e0da5883d80703eec9f. Żaden alias nie został włączony.

Przeskanowano 44 aktywne rozdziały z katalogu AA (26), ALG (11), AP (7) pod kątem 18 etykiet. Wyniki poza przenoszonymi jednostkami:
- AA-24 9995d1fccec9ac0b6e7b18c522418ae1793b9ed7: w.65,108,116,131 — cztery lokalne ref wymagają kwalifikacji AP-08; zachować całą treść AP-09.
- ALG-02 53508493c65c74c959ca3f40cacbbc91b28c7d09: w.898 i 985 — dwa lokalne ref do lem:extension-trivial i wn:maximal-point.
- ALG-04 0297e509eb297af611eaa138edea18912d4db083: w.556 — jeden kwalifikowany odsyłacz do AA-22; w.722–koniec dowodu wariantu liniowego — wydzielenie tw:noether-norm, zachować przypomnienie i geometryczne zastosowania, uwagę o wymiarze oraz wszystkie jednostki AP-09.
- AP-07 b1fe7cb5a24f62b97b62c147310cd48a554959ec: w.645 — wyłącznie aktualizacja odsyłacza do normalizacji (bez ponawiania odbioru matematycznego).
- AA-22 c87712ec3e972fa36b1d9f7bfc748eefdb8eec7f: cała treść przechodzi do AP-08; nie usuwać ścieżki z katalogu przed rozliczeniem identyfikatorów kolejnych rozdziałów, zachować historyczny blob w archiwum.
- ALG-01 6fa971231fe9b9d45089d0d06c5fd6a53dd7e6ae: w.648–689 tezy i kontrapozycja, od w.824 lemat niezależności, lokalizacja, Zariski, uwagi i dowody obu wersji do końca drugiego przykładu. Zachować w ALG kontekst algebraicznej domkniętości, wcześniejsze definicje, konstrukcję ciała ułamków (lem:frac-construction), przykłady nieprzenoszone, całą późniejszą geometrię. Zastąpić wydzielone bloki odsyłaczami z krótkim przypomnieniem hipotez. Bez utraty istniejących przykładów.
 
Osiem zewnętrznych wystąpień w czterech rozdziałach (AA-24 4, ALG-02 2, ALG-04 1, AP-07 1) wymaga uzgodnienia. Wyszukiwanie GitHub na domyślnej gałęzi nie znalazło próbnych etykiet; nie stanowi dowodu globalnego braku importerów. Pozostałe skrypty, odsyłacze przez xr i identyfikator dokumentu, rejestry, monolity i resolver wymagają kontroli w kandydacie. Nie deklarować kompletnej mapy globalnej.

## Granice przekazania
Wnioskujemy o ograniczony przydział AP-owner do AA-22, czterech odsyłaczy AA-24, wyodrębnienia wskazanej teorii ALG-01/04, dwóch odsyłaczy ALG-02 i jednego AP-07. Nie przejmować żadnej innej pracy. Przygotować atomowego kandydata na osobnej gałęzi, najpierw sprawdzić aktualne plany właścicieli, nie zmieniać aktywnych źródeł na ITER6. Zachować numerację AA-23+ i historyczne aliasy; wybór technicznego mechanizmu zachowania identyfikatorów poprzedzić sprawdzeniem reguł katalogu. Rejestry, manifesty, master, monolity, archiwa i CI/PDF do rozliczenia w kandydacie. Nie nadawano formalnego E3/DG-01 i nie uruchamiano CI.
