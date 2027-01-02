# DG-05 — złożenie istniejącego materiału

01.01.2027. Właściciel: kontynuacja podstawowego DG. [Kandydat](DG-05-orientacja-calkowanie-i-Stokes.tex), blob `ff8b0ab0277d923f52375e8e4ed883c47173564d`, nieaktywny. Przypięty odczyt `d53eb61c477c0af1ec758af293ac519c10e85c3c`; baza zapisu `eb7daf43fc88a148b7d12fccf66af6402bafc128`. 4 równoległe commity, 13 zmienionych ścieżek. 35/36 wejść identycznych; jedyna zmiana nadrzędnego planu to niezależny dopisek etapu 102 TD4-08, przeczytany, bez zmian wcześniejszego tekstu. Wszystkie źródła i pliki zapisu zgodne. Bloby wejściowe w `dg05_assembly.verified_paths` istniejącej mapy routing.json. DG01–04 niezmienione i zamrożone do centralnego odbioru.

## Rozdzielenie zastanych treści

| Zakres | Wybrane źródło AT09 | Historyczny DG10 |
|---|---:|---:|
| Podział jedności | 1083–1224 | 459–551 |
| Orientowalność, orientacje indukowane | 1225–1645 | 552–832 |
| Całkowanie na rozmaitości | 1646–1890 | 833–942 |
| Abstrakcyjne twierdzenie Stokesa, dwa przykłady, zerowanie całek | 1891–2324, 2547–2575 | 943–1162, 1328–1346 |
| Klasyczne wzory całkowe | 2325–2546: pomost i kanoniczne cele AM2-40 | 1163–1327 |

Z rejestru DG10–17 rozliczono wszystkie 19 jednostek DG10-u13–u31: 15 fizycznie w DG05 (pełniejsza odebrana wersja AT09); cztery klasyczne wersje przypisane już AM2-40. W AT09 dodatkowo przykład pierścienia z dwiema orientacjami i jego ilustracja, zachowane; nie tworzono nowych przykładów czy dowodów. Zachowano 3/3 historyczne indeksy DG10. Bibliografia odnosząca się do form i Stokesa z AT09; nie przenoszono dalszej bibliografii o triangulacji/homologii. Rozliczenie 25/25 etykiet historycznego zakresu: 21 fizycznych w DG05, 4 cele centralnego routingu do AM2-40. Z AT09 zachowano 23/27 etykiet (w tym dwie dodatkowe pierścienia), nowa etykieta rozdziału; łącznie 24, bez kolizji z 174 etykietami DG01–04.

| Etykieta historyczna (alias centralny otwarty) | Właściciel |
|---|---|
| `cor:stokes-ftc` | `AM2-40::ma2:ex:stokes-fundamental` |
| `cor:stokes-green` | `AM2-40::ma2:thm:green-circulation` |
| `cor:stokes-curl` | `AM2-40::ma2:thm:classical-stokes` |
| `cor:stokes-gauss` | `AM2-40::ma2:thm:gauss-divergence` |

Sprawdzono rzeczywiste środowiska AM2-40: wszystkie cztery wersje są tam już wyprowadzone z ogólnego Stokesa na podrozmaitości, w tym przypadek jednowymiarowy z informacją, że nie jest niezależnym dowodem Newtona–Leibniza. AM2-40 obejmuje klasyczne pola klasy C¹ (Gauss–Ostrogradski w dowolnym wymiarze ≥2), z jawną miarą i orientacją. DG05 pozostawia krótki pomost: formy Newtona–Leibniza, Greena, rotacji i strumienia, zależność od DG04. Pełne wcześniejsze wyprowadzenia pozostają w źródłach DG10 i AT09 do uzgodnionej migracji centralnej.

## Zachowany zakres i delty

4 sekcje merytoryczne, 16 jednostek, 8 dowodów (5/8 byte-identycznych z AT09, 3/8 zmiany lokalnych odsyłaczy i terminologii), 5 przykładów (1/5 identyczny, 4/5 zmiany odsyłaczy, terminologii lub doprecyzowania związku kompaktowej wstęgi z DG02), 3/3 identyczne bloki TikZ względem AT09, w tym 2/2 historyczne DG10. Nie zmieniano rachunków przykładów pierścienia i dysku. Przywrócono indeksy przy orientacji, orientacji brzegu i całce. W dowodzie o regularnym przeciwobrazie wskazano lokalną postać submersji DG01; przy koorientacji odwołanie do definicji wiązki normalnej DG02; przy wstędze zaznaczono część |t|≤1 całkowitej przestrzeni wiązki i przeskalowanie kąta. Terminologia zanurzenia kanonicznego i inkluzji liniowej zamiast dawnych włączeń. Samoodsyłacz DG-10 do Stokesa w AT09 zmieniono na właściwe porównanie AM2-40. Nagłówek i krótki pomost do kohomologii (funkcjonał całki modulo formy dokładne, odsyłacz do definicji i niezmienniczości przez homotopię) bez kopiowania teorii AT09. To etap złożenia, nie odczyt semantyczny DK-01.

## Dowody wcześniejszych odbiorów i zależności

AT09 blob `192dfb2f4a49c1b71e6f512dd7e37a0343ffd39a` — aktualne verified i E3 na zgodnym reviewed_blob, raport AT-08–12 formal-acceptance 15 XII. DG10 blob `fd6563b1969cfbedf9fd9d0635786e2fec6c9661` — pending/E0. AM2-30,38,40 zgodne z odbiorami na bieżących blobach. AM1-30 aktualny blob zgodny z przypiętym odczytem w formalnym raporcie AT09; porównano środowisko Newtona–Leibniza z historycznym reviewed_blob: te same założenia i teza, jawne typy i kwantyfikatory oraz dopiski o podziałach; metoda dowodu nie zmieniła się. AM2-39 obecny blob różny od historycznego, trzy potrzebne środowiska całki skierowanej, strumienia i wzoru formy strumienia 3/3 byte-identyczne (bez pełnej rewalidacji AM2-39). Rozdział nie ma już bezpośrednich kwalifikowanych odsyłaczy do AM2-39; weryfikacja służy powiązaniu z AM2-40. Nie awansowano statusów nowego kandydata z uwagi na zgodność źródeł; audyt naprawczy i odczyty delt do wykonania.

## Kontrola techniczna źródła i centralne zadania

36/36 zwykłych wystąpień i 11/11 kwalifikowanych sprawdzonych źródłowo, w tym 10 różnych celów kwalifikowanych. 10 różnych zwykłych celów w DG01, DG02, DG04. Bilans środowisk poprawny, skanery matematyczny i terminologii map (dokładne bloby narzędzi) self-test PASS i zero naruszeń. Brak uruchomienia resolvera i CI/PDF. Nie edytowano aktywnych źródeł. Trzy wystąpienia w DG01 do historycznego DG-10 wymagają centralnego zachowania ciągłości (dwie etykiety fizycznie w kandydacie). Aktywny AT09 w w. 3212 przy całce po torusie odwołuje się do dowodu `cor:stokes-green` w kontekście miary zero wykresów; istniejące rozumowanie już wskazuje Fubiniego, więc przy migracji odsyłacz należy odnieść do `AM2-30::ma2:thm:multiple-fubini`, nie do samego twierdzenia Greena. Historyczne etykiety rozdziału i 4 aliasy centralnie. Nie usuwano żadnego istniejącego materiału.

**Dalej:** DG05 — jeden odczyt naprawczy w kontekście DG01–04 i rzeczywistych delt, E3/DG-01, S3/R3 z DK-01, izolowana technika. Nie otwierać ponownie zgodnego AT09 i odebranych DG01–04 bez konkretnego powodu; zachować statusy i stare dowody. Formalny odbiór, centralny resolver, produkcyjny CI/PDF, rejestry i aktywacja otwarte.
