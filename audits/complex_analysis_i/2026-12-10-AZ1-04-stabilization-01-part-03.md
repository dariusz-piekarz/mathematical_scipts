# AZ1-04 — pierwsza stabilizacja, partia 3/3 (sekcje 4–5)

10.12.2026. Wejście a5c9f094fe2988832dfb5c012b93bc8972741d58, blob 059e3ade09bfe6f1c89a98e166491d271a61fd65, bez zmian TeX. AGENTS 618c1b2f9e100ef6d42383c81d6e18c3a866d656 oraz dokumenty §1, plan, rejestry ponownie pobrano i porównano z poprzednim punktem wznowienia. Przydział AZ I, szkic AZ1-04. Odrębny od audytu naprawczego odczyt wierszy 864–1641, 16 grup, 8 dowodów. Zależności AZ1-01 99a844b81bb8d224104e155350ca3988dcb67e85, AZ1-02 8d1392addfd1cf0d1d09bc99e1d18166f2df25e0, AZ1-03 6a7235de1819226b60878f91af8cbda40b2aefe2, AA-25 ebe32d859d5edbd97fec65bb2d9ab9623740fba6 zgodne. Hipotezy ZTA, kryterium zbieżności sferycznej i reguły złożenia zgodne z wcześniejszymi odczytami; nie ponawiano ich dowodów. Wewnętrzne zależności sekcji 1–3 na tym samym blobie.

| Jednostka (wiersze aktualnego źródła) | R3 | S3 | Dowód kontroli |
|---|---|---|---|
| 864–872 punkt stały | PASS | PASS | Typ M, punkt na sferze, warunek M(p)=p. |
| 874–922 liczba punktów stałych | PASS | PASS | Równanie kwadratowe, brak wspólnego zera licznika i mianownika, ZTA przy c≠0; c=0, d=a i b=0 rozliczone, identyczność osobno. |
| 924–944 sprzężoność | PASS | PASS | Typy F,M,Q i bijekcja zbiorów punktów stałych. |
| 945–1027 postacie normalne | PASS | PASS | Wybór normalizacji przez trzy różne punkty, afiniczność po ustaleniu ∞, niezerowa translacja i jej skalowanie, mnożnik λ≠0,1. Druga normalizacja różni się mnożeniem, zamiana punktów odwraca λ; przypadek λ=−1 jawnie rozliczony. |
| 1029–1052 typy | PASS | PASS | Cztery rozłączne klasy nieidentyczności, niezmienniczość kryteriów względem odwrotności, konwencja loksodromiczności jawna. |
| 1054–1093 sprzężoność postaci | PASS | PASS | Złożenie sprzężeń parabolicznych; Q permutuje {0,∞}, dwa przypadki wyczerpują możliwości, inwersja realizuje odwrotność mnożnika. |
| 1095–1118 ślad i tau | PASS | PASS | Ślad na wszystkich macierzach zespolonych 2×2, tau dla odwracalnych, jednorodność stopnia 2 licznika i mianownika. |
| 1120–1218 kryterium tau | PASS | PASS | Ślad cykliczny i wyznacznik sprzężenia, τ−4=(λ−1)²/λ; Im τ=y(1−r⁻²), r=1 i λ=−1, dodatnie i ujemne λ, przypadek nierzeczywisty. Identyczność wyłączona z klasyfikacji; faktoryzacja różnicy daje λ=μ lub λμ=1. |
| 1220–1229 iteracje, okres | PASS | PASS | Całkowity wykładnik, odwrotność dla ujemnych, najmniejszy dodatni okres istnieje z dobrego uporządkowania. |
| 1231–1337 iteracje postaci | PASS | PASS | Sprzężenie dla wszystkich n∈Z, translacja w+n, zbieżność do ∞ w obu kierunkach, λⁿw i kierunki granic; dla |λ|=1 stała dodatnia odległość kolejnych wyrazów wyklucza zbieżność, promień okręgu dodatni, okres równoważny λⁿ=1, punkty stałe mają okres 1. |
| 1339–1369 obszary i biholomorfizm | PASS | PASS | Otwarte wypukłe niepuste H,D, spójność, topologia sferyczna domknięć, holomorficzność obu kierunków. |
| 1371–1388 Cayley | PASS | PASS | det=2i≠0, biegun −i, obraz ∞ równy 1. |
| 1390–1497 obraz Cayleya | PASS | PASS | Różnica kwadratów modułów 4 Im z, oba wyjątkowe punkty, surjektywność przez bijekcję sfery, odwrotność i(1+w)/(1−w) dla w≠1; brak biegunów na odpowiednich obszarach. Domknięcie H zawiera ∞ przez in, domknięty dysk go nie zawiera; topologie odziedziczone. |
| 1499–1519 definicja phi | PASS | PASS | det=1−|a|²>0, przypadki a=0 i a≠0, biegun i obraz ∞ poprawne. |
| 1521–1602 własności phi | PASS | PASS | Różnica kwadratów modułów, macierze A_a A_−a=(1−|a|²)I, brak zer mianownika na domkniętym dysku, równość obrazów przez odwrotność, pochodne w 0 i a. |
| 1604–1641 przechodniość i zakończenie | PASS | PASS | Dziedziny i przeciwdziedziny ograniczeń, złożenie i jego odwrotność holomorficzne, a→0→b; obroty zachowują dysk, pełna klasyfikacja odłożona do AZ1-26. |

Czysta partia 3/3: 16/16 grup, 8/8 dowodów, 778 wierszy, bez nowych defektów R3, S3 i DG-01 wymagających zmian. Statyka: 35 unikatowych etykiet, 52/52 lokalnych wystąpień z celami, poprawne zagnieżdżenie środowisk; 13 kwalifikowanych wystąpień (9 celów) zachowano z udokumentowanej kontroli na tych samych blobach. Nie jest to wykonawczy resolver.

Domknięcie rundy 1: raporty stabilization-01-part-01 (blob 08e97e85e3496583b741acc2959be6f454a21849) i stabilization-01-part-02 (blob 8e18735aa99b79aee93828b7e6020b3c5e3c0f2e) oraz niniejszy raport pokrywają rozłączne zakresy 1–562, 563–863, 864–1641 na identycznym źródle i zależnościach. Razem 37/37 grup, 20/20 dowodów, 5/5 sekcji, 1641/1641 wierszy, pierwsza pełna runda 1/2. Druga runda i sceptyczny odbiór otwarte. Bez zmian źródła, przykładów, aktywacji, formalnych awansów, CI/PDF i ITER6. Pełne archiwa, resolver i rejestry centralne nadal otwarte. Następnie druga stabilizacja sekcji 1–2 (14 grup, 7 dowodów).
