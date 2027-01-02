# AZ2-08 — jeden audyt naprawczy

- Data: 01.01.2027, właściciel: AZ2-owner, przydział wyłącznie AZ2-08.
- Baza wznowienia: `23bdc79a6842364c2bbb0212d5cfe948253b4100`.
- Uzgodniony rodzic: `49240aac2c422b8b53a1b909515f96ac51c1c103`.
- Źródło: `drafts/pl/complex_analysis_ii/08-kohomologia-dolbeaulta-i-dualnosc-serrea.tex`.
- Blob przygotowania `6711cea4aeeaa1aecd406f299f0579126bb0519a` → `d9fa3d5735d25ddedbd3ed34aa426c14e5bea6ac` (1139 wierszy).
- Pełny odczyt autorski 5/5 sekcji, 1/1 etykietowanej definicji, 13/13 wyników i dowodów, tekst ciągły 5/5 sekcji; bez środowisk przykładów.

## Pokrycie i naprawy

| Jednostka (prefiks az2:) | Odczyt i naprawa |
|---|---|
| prop:dolbeault-sheaf-resolution | Sklejanie przekrojów, typ form, przemiana współrzędnych i bazy, lokalne rozwiązania składowe na wspólnym otoczeniu; ranga zero. Rozróżnienie surjektywności snopowej i globalnej. |
| prop:dolbeault-fine | Zwartość daje skończoność rodziny niezerowych nośników; zgrupowanie funkcji według pokrycia, nośniki endomorfizmów. |
| thm:dolbeault-comparison | Acykliczność AT-24 na zwartym X, rezolucja acykliczna KAT-24; iloraz i wyższe stopnie. Jawna normalizacja Theta_E przez morfizm łączący krótkiego ciągu Dolbeaulta, naturalność z morfizmów ciągów. |
| cor:dolbeault-finiteness | Skończoność i jednoznaczność harmonicznego przedstawiciela na mocy AZ2-07; w stopniu zero identyfikacja z przekrojami holomorficznymi. |
| prop:bundle-cohomology-exact | Dokładność snopowego ciągu z dokładności na włóknach; lokalne holomorficzne podniesienia i rozkład przez odwracalne minory, przypadek rangi zero; wyższe stopnie z Dolbeaulta. |
| def:serre-pairing | Kontrakcja czynników wiązkowych, transformacja obu współczynników i form współrzędnościowych; klasa c=Theta_L([alpha]), orientacja i całka zespolono-liniowa. |
| prop:serre-pairing-well-defined | Rachunek d(s omega)=(dbar_L s) wedge omega, brak brzegu i Stokes, dwuliniowość i niezależność od metryk. |
| lem:serre-harmonic-dual | Przemiana H i e^vee, jawna odwracalność zmiany map, gładka lokalna odwrotność i sklejanie, sprzężenie lokalnego równania formalnego adjointu. |
| thm:serre-duality | Oba kierunki niezdegenerowania, dbar z wedge dz=2i dx wedge dy, norma i kanoniczna orientacja; skończone wymiary, także zerowe, niezależność od pomocniczych metryk. |
| cor:structure-sheaf-h1 | Niepustość/zwartość/spójność, funkcje stałe, trywialna wiązka i wymiar różniczek z AZ2-07. |
| lem:point-sheaf-cohomology | Warunek snopowy i bijekcja morfizmów do snopa skupionego z odwzorowaniami źdźbła; przedłużanie po uzupełnieniu bazy; rezolucja iniektywna. |
| prop:point-exact | Lokalna identyfikacja tensoru z podsnopem meromorficznych przekrojów; mapy kanoniczne i skręcone włókno; dokładność na źdźbłach przez podzielność holomorficzną. |
| cor:point-cohomology-exact | Długie ciągi, ostatnie surjekcje z acykliczności snopa skupionego, skończoność. |
| prop:point-dolbeault-obstruction | Konstrukcja odcięcia, gładkie przedłużenia, j_*beta=dbar t; ustalono znak delta_+(v)=-Theta_L([beta]) poprzez dwa cofnięcia snopowych krótkich ciągów wzdłuż snopa lokalnie stałego i morfizm par (s,k)→(j^{-1}(kt-s),k). Po lewej -id, po prawej id; naturalność daje znak. Dzielimy tylko holomorficzny licznik znikający w p, nie dowolną funkcję gładką. |

Tekst ciągły: zweryfikowano zakres holomorficznych wiązek wektorowych vs liniowych, definicje snopów i przestrzeni form, operator, kohomologię i stopień zero, drobność, kontrakcję i konwencje metryczne, modele skręceń i rozróżnienie włókna od źdźbła. Nie dodano odrębnych wyników ani przykładów, nie przyjęto Riemanna–Rocha ani algebraiczności. Znak jest doprecyzowaniem istniejącej przeszkody, potrzebnym do użycia w AZ2-09. Wersja ALG-04 wyłącznie kontekstowa, nie przesłanka dowodu.

## Zależności i testy

11/11 przypiętych blobów zgodnych na uzgodnionym rodzicu, dodatkowo AZ2-03 zgodny z zamrożonym źródłem. 
| Źródło | Blob |
|---|---|
| AZ2-01 | `e792f462da2ac7adbf29e8196e36826fc8cae4a3` |
| TOP-24 | `2dcf32c8c5cf2cb7550e73a66e3d37c92cdd6171` |
| AZ2-06 | `fd09cf8c6cbfc532c3b0f8c3242b0420610b7ec6` |
| AZ2-05 | `79e2d1f0682225ba95bc157ffcaaf84177469afc` |
| AZ2-07 | `9a0ef185862d90db1beaf16532e38edccd06eb6c` |
| AZ1-12 | `d4158fe476e07f3252fc37b62875fd9324c8b03c` |
| TOP-09 | `192dfb2f4a49c1b71e6f512dd7e37a0343ffd39a` |
| KAT-24 | `9cde627131db132316eaf3b358343638bbdfbed8` |
| ALG-04 | `35888fbcc5b7415a0c06d763b76573ee37be49d3` |
| AZ2-04 | `ed05976fdabbfd842228586c1fa5730edad4fbf7` |
| AZ2-02 | `15b4a591f3cd4f5d9cc4010a5c45a357dab8cdc3` |
 
- Wszystkie 20 etykiet identyczne; 15/15 lokalnych i 37/37 kwalifikowanych wystąpień, 27 unikalnych celów; cele sprawdzone w rzeczywistych źródłach, brak kolizji z AZ2-01–07. To kontrola statyczna, nie odbiór wykonawczego resolvera.
- Izolowany parser: 37 jednostek, 75 segmentów, 42208/42208 znaków, 0 diagnostyk, self-test 21/21. Terminologia i mapy: 0 naruszeń; standardy: 0 kandydatów, self-test PASS. Cztery wersje narzędzi sprawdzone na rodzicu.
- 4/4 pomocniczych asercji SymPy: wyznacznik dbar z wedge dz; transformacja współczynników parowania; transformacja J_h; tożsamość z normą metryczną. Nie zastępują dowodu.
- Równoległe zmiany innych skryptów (w tym rejestrów wspólnych i AGENTS: terminologia Weierstrassa) pozostawiono; przypięte wejścia i plan AZ2 niezmienione. Nie modyfikowano rejestrów, rozdziałów AZ2-01–07 ani aktywnego katalogu.
- Formalny odbiór KAT-24 jest otwarty. E3/DG-01, S3/R3, techniczny CI/PDF i resolver pozostają otwarte. Nie nadano statusów formalnych ani nie uruchomiono kosztownego CI/PDF na tym etapie.

**Następnie:** jeden wspólny E3/DG-01 AZ2-08 na blobie `d9fa3d5735d25ddedbd3ed34aa426c14e5bea6ac`, następnie S3/R3 i odbiór techniczny.
