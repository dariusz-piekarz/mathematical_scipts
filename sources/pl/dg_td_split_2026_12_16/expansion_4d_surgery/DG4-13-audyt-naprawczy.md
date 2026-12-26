# DG4-13 — jeden audyt naprawczy

20.12.2026; przydział wyłączny: kontynuacja DG/TD, DG4-13. Zakres nowego materiału, zgodnie z §5.2 AGENTS.md. Baza odczytu `854656ec0561b7d332e78bc057c697efa9d850fb`, baza integracji `6292782fe134a74c941e484177fc326b126829c5`, blob przed `bcce6461ded9f6df0408423871d505e411193fa5`, blob po `452b83d9316957e6390154e30d6a94bd3c6cfbd0`. Wszystkie dziesięć zależności przypiętych w expansion.json ma te same bloby; bez ponawiania ich audytów. Sprawdzono delty gałęzi: zmiany poza DG/TD w HA, AZ I i frontendzie; wpisy dotyczące bieżącego zakresu i zależności w dwóch zmienionych rejestrach M/E nie uległy zmianie.

## Odczyt jednostek i naprawy

| Jednostka (etykieta) | Odczyt i rozliczenie |
|---|---|
| def:dg4-adj-compatible | Rzeczywista wiązka, liniowość włóknowa, dodatniość, symetria g_J, rama i orientacja. Doprecyzowano typ oraz dwuliniowość i gładkość metryki. |
| lem:dg4-adj-compatible | Odwracalność A z niezdegenerowania ω, −A²>0 i unikatowy P; gładkość przez odwracalną pochodną H↦PH+HP. J²=−id, zgodność i odzyskanie końców na metrykach g_J. Uzupełniono dodatniość i zależność parametryczną h_t. |
| def:dg4-adj-canonical | Znak minus, wyznacznik i dualność wiązki, naturalność c₁. Uściślono cofnięcie p*TX, włóknowe J_t i równość klas całkowitych przez j_t. |
| lem:dg4-adj-adapted | N z jądra surjekcji, ranga dwa, niezdegenerowanie, zgodne J. Wyraźny embedding, otwarte pokrycie z dopełnieniem zamkniętej powierzchni, sumowanie metryk i zachowanie obu podwiązek przez A. |
| thm:dg4-adj-formula | Normalna orientacja styczna–normalna zgodna z zespoloną; suma c₁, Euler stycznej i normalnej, równanie −K·a=2−2g+a². Uzupełniono przejście dla wyznaczników, transwersalne pole i hipotezy zastosowania TOP-11. |
| cor:dg4-adj-exceptional | g=0, a²=−1 daje −2=−1+K·a, zatem K·a=−1. Nie ma implikacji odwrotnej o istnieniu sfery. |
| def:dg4-adj-basic | Niezerowe zliczenie przy d=0 i b₂⁺>1; rozróżnienie struktur i c₁ przy 2-torsji. Uściślono orientację homologicz­ną, zwartość moduli i zliczenie, parowanie PD i skręcenie wiązką. |
| def:dg4-adj-simple | Pełny niezmiennik na algebrze z generatorem stopnia dwa i H₁ modulo torsja stopnia jeden. Zerowanie poza stopniem d, typ prosty dla wszystkich struktur o d>0. Bez utożsamiania z d=0 jednej struktury. |
| thm:dg4-adj-taubes | Weryfikacja klasy wyznacznikowej −K i sprzężonej K (GW-28), typu prostego w §3 Ozsváth–Szabó oraz u Auroux, warunek b₂⁺>1. Wyniki zewnętrzne, nie deklaruje się własnego dowodu. |
| st:dg4-adj-chambers | b₁=0,d=0,b₂⁺=1 dla skoku; mała perturbacja przy c²>0. Funkcja ściany zgodna z GW-29/GW-32. Uzupełniono definicję komór, normę i Cauchy'ego–Schwarza, wyprowadzono znak dla η=−tω, sprzężenie zmienia znak. |
| thm:dg4-adj-sw-positive | Zweryfikowano b₂⁺>1, a²≥0, nietorsyjność, rzeczywiste zanurzenie bez samoprzecięć, g≥1 i osobny warunek dla sfer. Auroux 3.2, Perutz 28.3; odwrócenie orientacji daje moduł parowania. |
| thm:dg4-adj-sw-negative | Cor. 1.7 Ozsváth–Szabó dokładnie g>0,a²<0, b₂⁺>1, typ prosty; nie rozciągnięto na sfery ani dowolną komorę przy b₂⁺=1. |
| cor:dg4-adj-canonical-bound | Taubes daje typ prosty i podstawowość K; dwa znaki a² rozliczone odpowiednimi nierównościami, g>0 i klasa nietorsyjna zachowane. |
| def:dg4-adj-min-genus | Doprecyzowano dziedzinę i wartości, w tym +∞, spójność i embedding. Odwrócenie orientacji daje G(a)=G(−a). Rozłączna suma: wszystkie składowe mają a_j²≥0, mieszane przecięcia znikają, nierówność trójkąta; torsja daje parowania zero. |
| cor:dg4-adj-min-genus | Wykazano brak torsji z dwuliniowości nad Z, dodatnia prawa strona wyklucza sferę, dzielenie nierówności przez 2 i minimum. Dla członu zero brak takiego wniosku z zastosowanej wersji; ujemny kwadrat wymaga osobnego wykluczenia sfery. |
| thm:dg4-adj-thom | Thm. 1.1 Ozsváth–Szabó, pełny zakres: brak dodatkowego ograniczenia b₂⁺ lub kwadratu. Prostszy argument tylko przy b₂⁺>1, a²≥0, g≥2. |
| st:dg4-adj-model-genus | Kwartyka K3 i gładki przekrój, spójność z Bézouta, orientacja zespolona. E(n) dla całkowitych n≥1, jawne odsyłacze do gładkości, spójności i modelu rzutowego TD4-17; włókno symplektyczne. Zastosowano pełne twierdzenie Thoma; E(2): K=0 i f²=0, E(1): b₂⁺=1. Bez dublowania rachunków historycznych. |

Odczyt tekstu ciągłego 6/6 sekcji: doprecyzowano lokalną konwencję PD (odwrotność oznaczenia TOP-11), χ i σ, typ H_g⁺, orientację homologicz­ną, powiązanie formy przecięcia z ewaluacją, rozróżnienie metryki g i rodzaju g, komory, powierzchnie spójne i niespójne. Zachowano wszystkie 17 jednostek, 8 dowodów, 18 etykiet. 29 lokalnych grup napraw, bez nowych przykładów i twierdzeń. Nie ma pominiętych jednostek w rundzie naprawczej.

## Weryfikacja zewnętrzna

- D. Auroux, [wykład](https://www.cmls.polytechnique.fr/cmat/auroux/math/cours-sw.pdf), Thm. 3.2 i Cor. 3.7(1): przypadki rodzaju, typu prostego.
- T. Perutz, [wykład](https://web.ma.utexas.edu/users/perutz/GaugeTheory/FullCourse.pdf), Thm. 28.3: χ₋ i składowe o nieujemnym kwadracie.
- P. Ozsváth, Z. Szabó, [The symplectic Thom conjecture](https://arxiv.org/pdf/math/9811087), Thm. 1.1, Cor. 1.7, Rem. 1.10, Thm. 3.1, opis pełnego niezmiennika s. 94–95. Wersja PDF identyfikuje arXiv:math/9811087v2. Odsyłacze do głębokich wyników zastępują odtwarzanie teorii cechowania, nie są deklaracją udowodnienia tych twierdzeń w rozdziale.

## Tania kontrola przygotowanego bloba

877 wierszy, 17 jednostek, 8 dowodów, 6 sekcji, 18 unikatowych etykiet, 14/14 lokalnych i 22/22 kwalifikowanych wystąpień odsyłaczy źródłowo. Zrównoważone środowiska i nawiasy klamrowe. Zachowano wszystkie stare etykiety; dodane odsyłacze do GW-30, ALG-06 i TD4-17 mają cele w przypiętych źródłach. 10/10 blobów zależności zgodnych. TD4-17 nadal nieaktywny, zatem produkcyjny resolver pozostaje do wspólnego odbioru. Nie uruchomiono CI/PDF, nie zmieniono globalnych rejestrów i katalogu. Brak pełnego aktualnego checkoutu do uruchomienia sync_code_listings.py --check; zakres nie zawiera listingów ani zmian ich stylu. Pilot: odczyt ręczny przypiętych źródeł, bez deklarowania wykonania CLI. Nie nadano formalnego E3/DG-01 ani DK-01.

**Następnie:** jeden wspólny E3/DG-01 z osobnym raportowaniem przykładów/rachunków i dowodów, później jeden S3/R3 i izolowany odbiór techniczny. Bez powtarzania audytu naprawczego.
