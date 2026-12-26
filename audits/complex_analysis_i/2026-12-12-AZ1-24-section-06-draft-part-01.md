# AZ1-24 — sekcja 6, szkic części 1: pojemność względna

12.12.2026. Wejście bab42234cc5258f356069fdaa51247e2f78d063f, stary blob e2f96508926c087c029af187c2f9d4c702c17643. Commit źródła 91dc02bb38c70ee32e9b2e408a9c20ae260dbf12, blob 5e1c4cf7b9d0605236e72556afa74c0b5b7e94d2. Odczyt zwrotny potwierdził identyczność prefiksu sekcji 1–5, Git: 269 dodanych i 0 usuniętych wierszy. Przydział właściciela AZ I bez zmian; szkic nieaktywny.

## Pokrycie i wybór normalizacji
Odczytano AGENTS, plan i rejestry oraz właściwe standardy. Wyszukanie ścieżek związanych z pojemnością, potencjałem i problemem Dirichleta oraz odczyt AZ1-22/23 i PDE-19: RRC jest właścicielem względnej pojemności wariacyjnej Dirichleta i obliczenia dla kul, zaś zapisane tam kryterium Wienera jest ograniczone do d≥3, z przywołaną równoważnością całkową. Nie przenoszono go do wymiaru 2. Pełne archiwa nadal otwarte. Dodatkowe źródło do późniejszego dowodu/redukcji: J. Björn, Adv. Math. 301 (2016), 804–819, arXiv:1504.08197, oraz wprowadzenie do The Wiener Criterion for Fully Nonlinear Elliptic Equations (https://pmc.ncbi.nlm.nih.gov/articles/PMC9900964/) — klasyczna równoważność całkowa dla Laplace'a i pojemności wariacyjnej. Nie użyto tego twierdzenia w zapisanych dowodach.

## Zapisane jednostki
- az1:def:green-energy-disk: g_B=−G_B, dodatnie symetryczne borelowskie jądro, wartość +∞ na przekątnej. Normalizacja RRC g_B/(2π), bez zmiany konwencji AZ I.
- az1:def:green-energy-capacity: energia nieujemna miar probabilistycznych, odwrotność infimum, konwencja dla pustego i nieskończonej energii; nie utożsamiano jeszcze z pojemnością wariacyjną.
- az1:thm:green-log-capacity-comparison: pełny dowód g_B≥log(5/4) i g_B≤H≤M g_B dla E⊂domknięty dysk(a,r), B=dysk(a,2r), H=log(4r/|z−w|), M=1+log(8/3)/log(5/4). Przejście do infimów i odwrotności, w tym zerowa pojemność, zbiór pusty, brak odejmowania nieskończoności.
- az1:thm:planar-condenser-normalization: 2π/log2 dla współśrodkowych dysków z przesunięcia prób gładkich i istniejącego twierdzenia PDE-19.

Dwie definicje, dwa twierdzenia, dwa dowody. Brak nowych przykładów. Odczyt tworzeniowy, nie odrębna stabilizacja ani audyt naprawczy.

## Zależności i technika
3 źródła bezpośrednie, 7 wystąpień atlasref do 6 różnych celów odczytanych w źródłach:
- AZ1-22 8a849fff11c18af19a7ff5006a190be130d9ea8e: az1:thm:disk-green-complex;
- AZ1-23 c841b0302a4be5e7ee69ce05ae7d395309fb6c70: az1:def:dirichlet-regular-point;
- PDE-19 aaebb2a942633c56d5a512aa5b02dc2726b119a6: def:pde19-cap, thm:pde19-wiener (wyłączenie d=2), lem:pde19-smooth, thm:pde19-balls.
Statyka całego szkicu: 2836 wierszy według licznika tekstowego, 41 różnych etykiet, 52/52 lokalnych ref, 51 atlasref (29 celów); bilans nawiasów i stos środowisk bez błędów. Bez checkoutu wykonawczego: kontrole tekstowe przez API; kompilacja, PDF, produkcyjny resolver, pełne archiwa, audyt naprawczy nowej części oraz odbiory formalne otwarte. Bez aktywacji i zmian ITER6.

Następnie: sekcja 6, część 2 — związek cap_{2,B}(E)=2π C_B(E), z pełnym uzasadnieniem dla dowolnych zwartych E (w tym pojemności zero); potem dyadyczna/logarytmiczna postać kryterium Wienera i dowód regularności. Nie uznano kryterium ani tożsamości pojemności za udowodnione.
