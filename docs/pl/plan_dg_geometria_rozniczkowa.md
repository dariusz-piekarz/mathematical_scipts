# Geometria różniczkowa — lokalny plan podstawowego DG

28.12.2026. Przydział użytkownika: uporządkowanie DG, równolegle z odrębnym strumieniem 4D/chirurgii. Plan nadrzędny: [podział DG/TD/DG4/TD4/TG3](plan_geometrii_i_topologii_rozniczkowej.md). Ten dokument rozlicza wyłącznie podstawowy DG. Nie przejmuje aktywnego zakresu DG4/TD4, TD ani TG3.

## Przydział

- Właściciel: kontynuacja podstawowego DG.
- Aktualny wyłączny zakres zapisu: `sources/pl/dg_td_split_2026_12_16/dg01_03/` i ten plan; wejścia aktywnego DG01/DG02/DG04/DG16 i rejestry współdzielone tylko do odczytu. Fragment TD-04 jest depozytem do przekazania właścicielowi TD (nie aktywacją ani przejęciem rozdziału).
- Ścieżki kolejnych kandydatów otwieramy po odczycie aktualnych źródeł, map i przydziałów. Produkcyjny katalog, aliasy, manifesty, wspólne rejestry, aktywacja i globalny resolver wyłącznie w uzgodnionym centralnym odbiorze.
- Pinned snapshot: `21fc0b0f0eefada1360eb46ef2f5ef2decc21504`. Szczegóły blobów: [mapa DG-01–03](../../sources/pl/dg_td_split_2026_12_16/dg01_03/routing.json).

## Kolejka DG

| Partia | Zakres | Stan |
| --- | --- | --- |
| DG-01–03 | Rozmaitości, wiązki, pola i przepływy | Kandydaci złożeni; relacje DG-02/DG16/DG04, DG-01/DG-17 i TD wymagają rozliczenia |
| DG-04–05 | Formy, rachunek Cartana, orientacja, Stokes, pomost de Rhama | Oczekuje; wykorzystać mapy dg03_04 i dg10_17 |
| DG-06–09 | Metryki, koneksje, geodezyjne, krzywizna | Oczekuje; uporządkować stare DG11–14 |
| DG-10–12 | Wariacja, porównania, holonomia, geometria podrozmaitości | Oczekuje; rozdzielić stare DG14/DG16 i rozliczyć granicę TD |
| DG-13–16 | Wiązki główne, Chern–Weil, Hodge, Spin/Dirac | Oczekuje; ogólnowymiarowy materiał R27–28, nie przejmować części 4D |
| DG-17–20 | Geometria zespolona/Kählera, potok Ricciego, pseudo-riemannowska, pomosty | Oczekuje; osobne granice z AZ/GAZ, TG3, GSK i ORB |

## Punkt wznowienia

[Pakiet DG-01–03](../../sources/pl/dg_td_split_2026_12_16/dg01_03/README.md): 120/120 etykiet historycznych, 52/52 zachowane dowody, 29/29 oryginalne rysunki, wszystkie 41 przykładów. Fragment przenoszony do TD-04 pozostaje odłożony. 0 zgłoszeń PASS formalnego. Audyty, CI/PDF i aktywacja otwarte. 

Następnie: naprawczy odczyt DG-01 sekcji 4–6, potem sekcji 7–11; DG-02 — ustalić kanoniczne definicje ograniczeń, podwiązek, ilorazów i wiązki normalnej z DG16 i rozliczyć zastosowania Grassmannianów z DG04. Bez ponawiania udokumentowanych odbiorów zgodnego zakresu; dla obecnych wejść DG01/DG02 rejestry wskazują E0 i oczekujący DG-01. Procedura: jeden audyt naprawczy, jeden E3/DG-01, jeden R3/S3, techniczny i przekazanie centralne. Brak formalnego awansu przed dowodami.

## Odczyt naprawczy DG-01, partia 1 (28.12.2026)

[Raport](../../sources/pl/dg_td_split_2026_12_16/dg01_03/DG-01-audyt-naprawczy-01.md): sekcje 1–3, 24 jednostki, 5 dowodów, 3 przykłady, 41 grup napraw. Blob `7c1376ef94e20c1c72e40a61c6f0f7dac1c074a0`; 59/59 etykiet i 13/13 TikZ zachowanych, sekcje 4–11 identyczne. Sześć nowych kwalifikowanych celów sprawdzono źródłowo; resolver, E3/DG-01, DK-01, CI/PDF i aktywacja pozostają otwarte. Następny krok: audyt naprawczy sekcji 4–6. Bez zmian w DG4/TD4.
