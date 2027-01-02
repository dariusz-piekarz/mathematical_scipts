# AZ1-29 — sekcja 3, partia 2: dowody rozcinania i twierdzenia o końcach pierwszych

13.12.2026. Przydział czatu AZ I, gałąź az1-29-boundary-2026-12-13. Źródło drafts/pl/complex_analysis_i/29-zachowanie-na-brzegu.tex, commit 6d03531f61ff067934681c78aed2cd008d33a087, blob 93001800b73dc81596347cbabbf4613f64dfd3d6; poprzedni blob a8204fa65146b2724d2bc19fe33fbf7c4f0c699a, pośredni commit dd18f1ca91e5030e82e4edb3730a0ea11df2d209. Odczyt AGENTS.md i wymaganych standardów, planu, inwentaryzacji i rejestrów na gałęzi. Bez zmian ITER6.

## Nowe jednostki i dowody
- az1:lem:prime-radial-limits: całka pola, granice radialne p.w., zerowa miara włókna punktu brzegu (logarytm modułu, średnia harmoniczna, Fatou).
- az1:lem:prime-small-preimages: dla spójnych zbiorów przy okręgu o małych obrazach, niezanikające średnice przeciwobrazów wymuszałyby jedno włókno radialne dodatniej miary.
- az1:lem:prime-crosscut-preimage: istnienie granic przeciwobrazu na końcach, odróżnienie końców przez małe obrazy łuków, zachowanie rozłączności domknięć.
- az1:lem:crosscut-separation: redukcja do dysku, dwie krzywe Jordana, rozłączność wnętrz i lokalne rozcinanie z Jordana–Schoenfliesa, pokrycie dysku.
- az1:lem:prime-chain-existence: konstrukcja sektorów o małej energii, wybór promienia i dwóch kątów, unikanie skończonego zbioru wcześniejszych końców, zagnieżdżanie.
- az1:lem:prime-chain-disk-point: przeciwobrazy odciętych obszarów mają zanikające średnice i tworzą bazę otoczeń jednego punktu okręgu; rozłączność kolejnych domknięć wyklucza końce przekroju.
- az1:thm:caratheodory-prime-ends: dopisano pełny dowód wcześniej sformułowanego twierdzenia: bijekcja klas i okręgu, ciągłość obu kierunków, jednoznaczność.

Łącznie sekcja 3: 20 jednostek, 15 dowodów; nowe w partii 6 jednostek i 7 dowodów. Cały szkic: 30 jednostek, 24 dowody, bez przykładów. Statyczna kontrola środowisk, unikatowości etykiet i lokalnych ref zaliczona. Nie jest to audyt naprawczy ani stabilizacja.

## Zależności i status
Odczytano cele i sformułowania AZ1-19 (blob d08edb23eb4ac9f8a8e2568b3850f6473bad39bf, az1:cor:harmonic-log-modulus, az1:thm:harmonic-mean-value) oraz ME-08 (f3b6b0a687891c507585dabd9738ef8acad83c7b, thm:fatou). AM2-30 (2d81b6fe775c2cf77edba2c7afe8cfcf264c2cbb, ma2:eq:multiple-polar, ma2:thm:multiple-tonelli i wcześniej sprawdzony wzór zamiany zmiennych); AZ1-28 cc4de72fad9ec9defb980e93293668c87c721271. Wykorzystano lokalne lematy małych obrazów łuków i modelu Jordana. Usunięto przytoczenie twierdzenia Carathéodory'ego i rozcinania jako nieudowodnionych kontraktów; dowody nie zakładają przedłużenia f do brzegu. Wciąż wykorzystuje się zewnętrzne twierdzenie Jordana–Schoenfliesa z sekcji 2. Numeracja odsyłacza bibliograficznego do Pommerenke z raportu 03 nie jest potrzebna do obecnego dowodu; nie potwierdzano jej ponownie i nie opiera się na niej odbioru.

Kwerenda semantyczna i archiwalna pozostaje niepełna. Do audytu naprawczego: kompletność typów i oznaczeń (w tym miary w całkach iterowanych, uzasadnienie granicy E_d i odsyłacz do zbieżności zdominowanej), dokładna zgodność zależności, szczególnie konstrukcja sektorów oraz obie strony równoważności. R3/S3, 2+1, E3/DG-01/DK-01, CI/PDF i aktywacja pozostają otwarte. Następnie: sekcja 4, zbieżność jąder Carathéodory'ego; po sekcji 5 audyt naprawczy całego nowego materiału. Bez ponawiania AZ1-01–28.
