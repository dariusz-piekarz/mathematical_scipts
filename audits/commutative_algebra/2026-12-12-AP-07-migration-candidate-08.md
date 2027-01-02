# AP-07 — wykonanie ograniczonej migracji, partia 08

Użytkownik potwierdził przydział wprost przez „k”. Wpisy koordynacyjne na ITER6: aaccc119af0041fbb58690af9c991fd6632c06da (AP), 66f155f83c9844f15324ebb9be4c313fd5968327 (AA), 571304f560e9c6d672bd8679bf7c82ee294c1e61 (ALG). Odczyt AGENTS i planów; 5/5 blobów źródłowych zgodnych z pakietem 07 przed zapisem. Nie edytowano źródeł produkcyjnych.

## Źródła kandydata

| Źródło | Aktualny blob | Etykiety | Dowody | Przykłady |
|---|---|---:|---:|---:|
| AP-07 | 65a88b9cf166cad7f943664ca1cd16389f6f3db9 | 19 | 9 | 7 |
| AA-24 | 413ac6881106680e77ba912780f1b9c617053eed | 5 | 3 | 2 |
| ALG-01 | 6fa971231fe9b9d45089d0d06c5fd6a53dd7e6ae | 23 | 23 | 27 |
| ALG-03 | bbe2774446647deaa127992bf3632f2922a433a1 | 10 | 8 | 11 |
| ALG-04 | 0297e509eb297af611eaa138edea18912d4db083 | 90 | 54 | 47 |
| ALG-12 | 062c3dbd9d5aa77598a51b8d9a123de907a1f272 | 34 | 15 | 8 |

AP-07 identyczny z odebranym szkicem. AA-24: 18 etykiet przeniesiono, 5 zachowano, 3 dowody z kwalifikowanymi odsyłaczami, oba przykłady znakowo identyczne. Zachowano interpretację geometryczną ALG-03 i kontekst normalizacji, wymiaru i ciał ułamków. ALG-01: trzy lematy wycofane, 22/23 pozostałych dowodów identycznych, lemat Zariskiego zachowany ze zmienionymi odsyłaczami; 27/27 przykładów identycznych. ALG-03: 7/8 dowodów identycznych, jeden odsyłacz w pozostałym; 11/11 przykładów identycznych. ALG-04: 5 etykiet i 5 dowodów powielonej teorii wycofane, zachowane etykiety sekcji i zastosowania; 51/54 pozostałych dowodów i 46/47 przykładów identycznych, reszta z odsyłaczami. Jedyny wycofany nieetykietowany przykład moniczności ma odpowiednik w AP-07, w ALG zachowano kontrast 2T-1 i odsyłacz. ALG-12: 14/15 dowodów identycznych, jeden z dwoma odsyłaczami, 8/8 przykładów identycznych. Trzy archiwa przed migracją odczytano: wszystkie trzy bloby identyczne z pierwotnymi.

## Odsyłacze i technika
26 nowych kwalifikowanych aliasów i 3 przepięcia AA-40→AP-07, 29/29 w aktualnej konfiguracji; alias ostrza AA-40 pozostaje do AA-24. Wszystkie jawne cele AP-07 w sześciu źródłach istnieją. Brak wycofanych lokalnych ref w edytowanych fragmentach. Brak nowych etykiet w ALG. Manifesty AP, AA i dwóch tomów ALG uzgodniono z aktualnymi SHA256 i rozmiarami. Master/katalog AP 7 rozdziałów. Test test_ap_migration.py zmieniony z 6 na 7, dodano regresję 29 historycznych aliasów i 5 odroczonych celów oraz zachowanie aliasu ostrza. Testy wykonawcze jeszcze nieuruchomione. Odbiory historyczne zachowane; formalne E3/DG-01 dla AP-07 oraz aktualny CI/PDF i resolver pozostają otwarte. Nie ponawiano odebranych rachunków ani matematyki.

Następnie uzgodnienie rejestrów i odczyt rzeczywistych różnic odsyłaczy oraz testy regresji, PR/CI, odbiór PDF, formalny odbiór i scalenie po wymaganych bramkach.
