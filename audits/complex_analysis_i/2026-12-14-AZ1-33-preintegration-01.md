# AZ1-33 — rozliczenie pokrycia i kontrola przedintegracyjna, partia 1 (14.12.2026)

Źródło drafts/pl/complex_analysis_i/33-holomorficzne-rownania-rozniczkowe.tex, blob 7b86f853e9d3e47082502f424063390d88ebaff8, HEAD przed raportem d3f9380e8e0b26136d31d3e5ecebba1651fe96d5. AGENTS 763afaeca98643e8f8aed77158cfb218cd010b2c, DK-01 8efe8e6c92bec3ce23a40b6ed805ed5e6589402e. Bez ponawiania dowodów.

## Pokrycie merytoryczne DK-01 / DG-01 / E3

| Sekcje (wiersze) | Jednostki R3/S3 | Dowody 2+1 | Sceptyczny raport na aktualnym blobie |
|---|---:|---:|---|
| 1–2 (1–478) | 4/4 | 3/3 | fb3ddcb057cd7e2cdfc7744c58ae889c326ffdee |
| 3 (479–687) | 4/4 | 3/3 | b0e2796a4df004a8cd3c4c7d7b3d0afe432d168a |
| 4 (688–983) | 5/5 | 4/4 | bb0ec4002cf2658415b0c95108e49e5d0e7bbd5c |
| 5 (984–1505) | 5/5 | 4/4 | 340f1dcef11296cb0d993bdd7d8fff4877a7c836 |

Wszystkie raporty obejmują tekst ciągły i rozliczają R3/S3 osobno według etykiet. Plan dokumentuje naprawy, oba czyste odczyty oraz dodatkowe rozliczenie istotnej naprawy twierdzenia rezonansowego f1212fb: 55cebfbc3f87162efe352dc15bd2cc6321a9ba8e, ea02d64adef46e2ef88bf1b19adaf44400c3ff82 i sceptyczny odczyt 340f1dc. DK-01 merytorycznie PASS (18/18 jednostek, 14/14 dowodów, tekst ciągły; brak niepokrytego zakresu). Pokrycie merytoryczne DG-01 kompletne na tym blobie. Inwentaryzacja środowisk: 4 definicje, 7 twierdzeń, 2 lematy, 2 stwierdzenia, 3 wnioski, 14 dowodów. Nie ma formalnych przykładów ani osobnych rachunków przykładów do ponawiania; rachunek możliwości C=0 stanowi fragment dowodu twierdzenia, odebrany 2+1. E3 merytorycznie bez otwartych przykładów. Formalne E3/DG-01 i wpisy rejestrów pozostają otwarte do aktywacji i wymaganych CI/PDF.

## Kontrola wejść i kwerenda

Przypięty ITER6 f1e72158e6fb76f0703b583811fc64e4b1a6abf9, drzewo kompletne (9195 wpisów, bez truncation), brak ścieżki AZ1-33. Przypięty kandydat PR #61 ed64dedea83775479f32cc5af5d9158e4a741a23. PR otwarty, niescalony; stan mergeability zmieniał się w trakcie odczytu (false, potem true/unstable), więc nie traktujemy go jako stabilnego dowodu bramki. Zgodność ośmiu bezpośrednich blobów na kandydacie #61, siedmiu na ITER6:

- AZ1-03 6a7235de1819226b60878f91af8cbda40b2aefe2; AZ1-08 364977f823fb630b0b4527625b960e003c1d8ba8; AZ1-09 a4d65eb2a4b36b2d7c34be313b291b8da818c559; AZ1-11 d65646d3192f9a5a5396e7f7d8767c84af357ffe; AZ1-15 3069de24d94968db4b7f016c192c1badbea7f516.
- DA-05 e640b1cef04d507838f25f5bc575cd2e753b734a; TOP-04 2f9c415001ae94d1a5b61d542f3aa7733f178f40.
- AZ1-32 abfa9578f951373863ff1da15a8992cc4c457990 tylko na kandydacie #61; brak aktywnej ścieżki na przypiętym ITER6. Wymaga integracji tej rzeczywistej zależności.

Statyka źródła: 25 unikatowych etykiet, 45/45 lokalnych ref/eqref, 28 wystąpień atlasref do 18 różnych celów. Kontrakty sprawdzone w istniejących raportach; nie jest to produkcyjny resolver. Właściciele już wykorzystanych wyników: DA-05 — macierz fundamentalna i algebraiczny wzór Abela; AZ1-32 — ogólne przedłużanie analityczne i monodromia; TOP-04 — grupa podstawowa; AZ1-03,08,09,11,15 — wyniki analizy zespolonej. Nie powtarzano dowodów tych właścicieli.

Wstępna kwerenda ścieżek na pełnym drzewie: brak pliku AZ1-33, brak rozdziału w nazwie poświęconego holomorficznym ODE lub metodzie Frobeniusa dla ODE; trafienia tytułowe DA-05/14/16, AZ1-14, LA-22 (postać macierzowa Frobeniusa), GT-15 (Frobenius w teorii Galois), procesy stochastyczne i PDE są kandydatami sąsiednimi, nie dowodem duplikatu. W archive/ i sources/ 115 ścieżek .tex/.md; sprawdzenie nazw nie wystarcza do wykluczenia właścicieli w tekście. Pełną kwerendę leksykalną przygotowano na izolowanej gałęzi az1-33-owner-scan-2026-12-14, commit 668012e229f3e64f859c8f4436048919302658cc, workflow .github/workflows/az1-33-owner-scan.yml na przypiętej bazie ITER6, skanujący ścisłe UTF-8 w chapters/archive/drafts/sources/books dla polskich i angielskich wariantów. Trigger push zapisany; przy odczycie API brak zarejestrowanego przebiegu (workflow_runs=[]). Kwerenda pełna OTWARTA, nie PASS; konieczny odbiór logów i semantyczne rozliczenie trafień. Nie zmieniono ITER6 ani #61.

Następnie: odbiór izolowanej kwerendy właścicieli/archiwów, rozliczenie trafień, kontrola stanu #61, manifestów i czterech rejestrów na aktualnej bazie przed atomową aktywacją. Bez ponawiania 2+1. Formalny E3/DG-01, produkcyjny resolver i CI/PDF otwarte.
