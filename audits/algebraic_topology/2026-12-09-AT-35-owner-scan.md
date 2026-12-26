# AT-35 — kontrola właścicieli i etykiet przed aktywacją

Data 09.12.2026. Staging 5a6be6a668d5de5b71e289b77826ed4a9e46613c; ITER6 w momencie kontroli 490f9b5415b65fc2d73ae8c44f808356863a602f (9 równoległych commitów LIE/AL, bez zmian kandydata AT-35 i jego kwalifikowanych zależności; wspólne rejestry wymagają późniejszego uzgodnienia).

## Skan źródeł i etykiet
- 35/35 aktywnych rozdziałów AT (00–34), 3 współdzielone moduły rozdmuchania punktu i słabego twierdzenia Lefschetza oraz books/pl/algebraic_topology.tex odczytano i przeskanowano na stagingu. Każda z 64 etykiet kandydata zawiera at-equiv; brak wystąpień tego prefiksu w etykietach 39 porównanych plików. 0/64 kolizji w obrębie tomu.
- Trafienia AT-13 (wiązki główne, EG), AT-14/15/30 (potęgi ekwiwariantne), AT-24 (cytat Bredona o małych sympleksach), AT-27 (monodromia), AT-34 (moduły i kohomologia grup) nie wskazują konkurencyjnego ogólnego rozdziału ekwiwariantnego. AT-33 i AT-34 jawnie odsyłają dalszą teorię ekwiwariantną do następnego rozdziału.
- Przeskanowano pozostałe 15 archiwalnych plików DG 01–04, 10–20, domykając 20/20 tego archiwum. Trafienie DG-04 wiersze 2307–2345: pola spinorowe jako ekwiwariantne odwzorowania na wiązce głównej Spin(n), odrębna specjalistyczna konstrukcja. Pozostałe 14 plików bez trafień.
- W monolicie AT (wiersze 16285–16351) odczytano kontekst zewnętrznych kwadratów Steenroda: EΣ₂ ×_{Σ₂}(X×X) jest szczególnym zastosowaniem konstrukcji Borela, a nie jej ogólną teorią.
- Łącznie 25 archiwalnych źródeł (20 DG, trzy kandydatury AT, monolit AT, monolit KAT) oraz 39 plików aktywnego tomu. Pełny globalny skan pozostałych skryptów i archiwów nie jest zakończony. Globalna walidacja właścicieli oraz wykonawczy resolver otwarte.

## Stan zapisu
Przygotowano w pamięci wstawienie identycznego bloba 22a1e4bb8a69f6e11be085de1e03bc4b8a212e8f po AT-34, przed dodatkiem AT-31, i uzgodnienie pięciu katalogów/rejestrów (36 pozycji, E0, DG-01 in_progress, dowody merytoryczne zachowane). Zbiorcze wywołanie API zakończyło się błędem protokołu HTTP/2; ponowne odczytanie HEAD potwierdziło 5a6be6a, zatem nie zatwierdzono żadnej aktywacji. Bez CI/PDF i formalnych awansów. ITER6 nietknięty. Następnie ponowić zapis etapami, preferując osobne bloby i atomowy commit drzewa; nie nadpisywać cudzych wpisów przy integracji z ITER6. 
