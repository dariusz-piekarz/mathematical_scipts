# AZ1-24 — audyt naprawczy sekcji 6, części 1–2

12.12.2026. Wejście: blob 3b6711d832fc171b7df51d0e14a76b50a3481b72, plan e5af6098b285a1eaa8579f52acbd825e96eab53d. Commit źródłowy ce25f3504e81cff938f600ec0883098af609b275, nowy blob a121ba485d505c0c18844d4ddb678d4eb3155781. Przydział właściciela bez zmian; szkic nieaktywny. Odczyt AGENTS, standardów, planu i rejestrów; porównano źródła. Sekcje 1–5 i część 3 sekcji 6 bajtowo niezmienione.

## Pokrycie jednostek

- az1:def:green-energy-disk — R3: naprawiono jawne przedłużenie jądra na pary z jedną zmienną brzegową, nie definiując wartości na produkcie brzegów. S3: doprecyzowano typ G_B, zakres par, wspólny kontekst i znak. Normalizacja −G_B/(2π) dla −Δ zgodna z AZ1-22.
- az1:def:green-energy-capacity — R3: uzupełniono dobre określenie infimum i odwrotności, niepustość rodziny miar, przypadek pusty i nieskończoną energię. S3: typy I_B, v_B, C_B, miara produktowa i jej σ-ciało.
- az1:thm:green-log-capacity-comparison, dowód 1/4 — R3: poprawny rachunek kwadratów modułów, stała log(5/4), porównanie jąder i infimów, przypadki zerowe. Doprecyzowano zakres oszacowania na całym domkniętym dysku o połowie promienia, potrzebny w części 3. S3: typy x,y,M, zakres L i uzasadnienie całkowalności części ujemnej.
- az1:thm:planar-condenser-normalization, dowód 2/4 — R3: prawidłowe przesunięcie klas dopuszczalnych i współczynnik 2π/log2. Dopisano równość całek, bijekcję i właściwy warunek na otoczeniu. S3: typ prób oraz H^1_0(B), odsyłacz do jego definicji.
- az1:lem:green-measure-energy-dual-norm, dowód 3/4 — R3: sprawdzono oba kierunki i stałą 1/(2π). Naprawiono zakres całkowania jądra w regularyzacji (argumenty rzeczywiście należą do B), konwencję 0·∞, mierzalność uśrednienia, uzasadnienia różniczkowania splotu, równość dystrybucyjną i klasyczną, konstrukcję odcięć przy brzegu, granicę na przekątnej, DCT i Fatou. S3: typy H, H', F_σ, miary Radona i ich przedłużenia, gęstości, jądra regularyzacji, parametry i normy. W szczególności nie wymagano zawierania nośnika σ w dysku o połowie promienia. Nie wykorzystano wartości punktowych klas Sobolewa.
- az1:thm:green-dirichlet-capacity-equality, dowód 4/4 — R3: obie nierówności, przypadek zerowy, masa miary c, energia 2πc, normalizacja i równość produktu miar. S3: jawne parametry, definicja przedłużenia miary, funkcjonał T i jego zespolone liniowe przedłużenie, oszacowanie dystrybucyjne. Uzasadniono podział przypadków istnienia miary skończonej energii.
- Tekst ciągły: jawny wspólny kontekst, zmiana znaczenia H, norma gradientu, przedłużenie przez zero na kostkę i zupełność, znaczenie przestrzeni Sobolewa oraz zakres normalizacji.

53 lokalne grupy zastąpień, 152 dodatkowe wiersze netto. 4/4 dowodów i 6/6 jednostek numerowanych oraz tekst ciągły odczytane w audycie naprawczym. Nie stwierdzono zasadniczego błędu tez ani współczynnika 2π; wykryte luki w dobrym określeniu i szczegółowości naprawiono. Nie zalicza się tego odczytu jako czystej stabilizacji.

## Zależności i technika

24/24 wystąpień atlasref w naprawianym zakresie wskazuje cele odczytane w źródłach. 9 źródeł z części 1–2 zgodnych z poprzednimi blobami: AZ1-21, AZ1-22, AZ1-23, PDE-19, PDE-09, ME-08, ME-12, FA-13, DT-01. Dodatkowy odczyt ME-20 72a7b0cd58580c2b23bfeb020cca0fb2004cd96c (def:radon-measure-20). Dwa dodane wystąpienia: PDE-09::sec:pde9-zero i ME-20::def:radon-measure-20. Statyka całego szkicu: 4626 wierszy, 48 różnych etykiet, 77/77 lokalnych ref, 81 atlasref (42 cele), poprawny bilans nawiasów i stos środowisk. Odczyt zwrotny potwierdził zakres zmian. Bez checkoutu wykonawczego: kontrole tekstowe przez API; produkcyjny resolver, pełna historia archiwalna, kompilacja, PDF oraz odbiory formalne otwarte. Część 3 wymaga osobnego odczytu matematycznego i weryfikacji bibliografii (nie ponawiano tu weryfikacji źródeł zewnętrznych). Bez aktywacji i zmian ITER6.

Łącznie audyt naprawczy 26/31 dotychczas napisanych dowodów. Następnie część 3 sekcji 6: 5 dowodów i 5 jednostek, z kontrolą rzeczywistych styków z naprawionym materiałem i bibliografii; później usuwalność osobliwości.
