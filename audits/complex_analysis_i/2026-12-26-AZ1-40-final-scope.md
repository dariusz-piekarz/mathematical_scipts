# AZ1-40 — odbiór techniczny i formalizacja (26.12.2026)

Kandydat techniczny `283a18a36e3a9217262eaf0cdb50488d14505fdf` (ten sam udokumentowany odbiór pełnego AZ I co AZ1-46); baza i rodzic przygotowania zapisu `f473c37a3d784ee03dc682467597bbed3bf49fa6`. Aktywny rozdział `chapters/pl/complex_analysis_i/40-teoria-nevanlinny.tex`, blob `7f0ebcda62968505b099e7c7400d096fb353bb57` identyczny od korekty typograficznej 18.12.2026, 43999 bajtów. Kwerenda delty od kandydata: wyłącznie formalizacja AZ1-46 i niezwiązany HA-24 (jego źródło, raport, rejestry, plan); ani źródła AZ I, ani właściciele AZ1-40, master, manifest, katalog, testy, parser ani workflow AZ I niezmienione. Zachowano wszystkie świadectwa przygotowania, naprawczego, bezpośredniego E3/DG-01, R3/S3 oraz lokalnej rewalidacji składu z 18.12.2026. Nie ponawiano odczytu merytorycznego ani kompilacji.

## Odbiór techniczny

- 51968274189 PASS (job 160678128087): 39 zestawów, 90/90 regresji, shared-listings i scope PASS, trzy przebiegi LaTeX i stabilne AUX/TOC; manifest/migracje 51968274240 PASS.
- 51968274094 PASS (job 160677633429): 1154 dokumenty, 25527 etykiet, 0 nierozwiązanych, niejednoznacznych i kolizji wewnątrz skryptu; 5666 external_resolved, 237 alias_resolved, 3 included_resolved, 30818 resolved; 0 ostrzeżeń parsera; 5774 kwalifikowanych, 0 legacy i 0 nieprawidłowych odsyłaczy czytelniczych. AZ1-40: 17 wewnątrzdziałowych odsyłaczy, 0 międzydziałowych i nierozwiązanych; lokalnie 17/17 kwalifikowanych oraz 20/20 lokalnych.
- 671 stron fizycznych; AZ1-40 drukowane 538–550 (fizyczne 548–560), oględziny 13/13 oraz sąsiednie 537, 551. Artefakt 17919518784, SHA256 PDF dc669a9024c2f277226602bf6b9e2728543d982ad26b245d81ac533565526a45. Brak overfull, brakujących znaków, niezdefiniowanych lub wielokrotnie zdefiniowanych odsyłaczy; AUX/TOC stabilne. Poprawiony akapit §2 (drukowana 541) czytelny, bez wyjścia poza margines.
- ZIP PDF SHA256 `5ca7a500b471f42b6710bce9b42dcb1b81c8ac906ce2abbfaf44d52be1bb87d6`, ZIP resolvera (artefakt 17919368320) SHA256 `bc95136ae3130121c8483062982e90a88cdad321b6accb6a5a89fcdcfc97c6e1`. Obejrzano render 15 stron (13 rozdziału i 2 sąsiednie), sprawdzono marginesy, bloki i brak znaków zastępczych; nie oglądano pozostałych 656 stron przy tym odbiorze. Scope PDF 17919758853: wyłącznie AZ I, 50 rozdziałów, reference_required.
- Terminologia i standardy na kandydacie PASS. Pełne application checks 51968273954 jeszcze trwają; odbiór aplikacji i globalne S odrębnie.
- Wcześniejsza wada 114,78204 pt z audytu 18.12 nie występuje na bieżącym PDF. Pozycje rozdziałów 39–41 w AUX: 532, 538, 551.

## Formalizacja

- 14/14 jednostek, 10/10 dowodów, 4/4 sekcji tekstu, E3 0/0 wydzielonych przykładów (krytycznie sprawdzone rachunki i przypadki brzegowe w dowodach; brak przykładów nie był automatycznym PASS), DK-01 14/14 R3 oraz 14/14 S3, tekst 4/4. Bezpośredni E3 na `dfd97921cfbb4af5ce280a54a1a9b17af023b461` zachowany, zgodność DK i E3/DG-01 po korekcie audytowej udokumentowana 18.12.
- Wszystkie 6/6 właścicieli zgodne z aktualnym drzewem i świadectwami:
  - `chapters/pl/complex_analysis_i/02-rozniczkowalnosc-zespolona.tex`: `8d1392addfd1cf0d1d09bc99e1d18166f2df25e0`
  - `chapters/pl/complex_analysis_i/15-funkcje-meromorficzne.tex`: `3069de24d94968db4b7f016c192c1badbea7f516`
  - `chapters/pl/complex_analysis_i/21-funkcje-subharmoniczne.tex`: `7def7627e7a79fdd258e4a1ad5fe892fb37046a1`
  - `chapters/pl/complex_analysis_i/37-twierdzenie-mittag-lefflera.tex`: `e8d4fdfb483b4feb7833b5ef88b1ee69b1172503`
  - `chapters/pl/complex_analysis_i/38-funkcje-calkowite.tex`: `027731538aa77ff1f88fa6b10207f5f4f4e926a8`
  - `chapters/pl/complex_analysis_i/39-rozklad-wartosci.tex`: `f9ee9a566032da0733c0aef6d6e67468fa59861e`
- DG-01 verified, E3, DK-01 pass, R/CI/PDF pass; S unknown do końcowego globalnego S. Uzgodniono cztery rejestry wyłącznie dla AZ1-40.
- Wycofano nieaktywną kopię audytową `eeb843e4514a4c7d17df73116d96d04ea7de02a8` po porównaniu bajtów poza komentarzem pierwszego wiersza, zachowaną w historii Git. Regresja final_scope 3/3 PASS na izolowanej kopii (projekcje rejestrów na wymagane pola testu). Nie zmienia się wejść kompilacji, bez kolejnego CI/PDF.

50/50 aktywnych, 50/50 rekordów DG-01 verified i E3 na zgodnych blobach aktywnych. Nie jest to globalny S 50 rozdziałów; następnie uzgodnienie dowodów zależności oraz jeden audyt spójności całego zakresu.
