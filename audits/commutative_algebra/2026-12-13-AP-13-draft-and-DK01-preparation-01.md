# AP-13 — szkic i przygotowanie DK-01, partia 01 (13.12.2026)

Przydział AP-owner: wyłącznie nieaktywny szkic `drafts/pl/commutative_algebra/13-algebry-z-gradacja-szereg-i-wielomian-hilberta.tex` na `ap-13-inactive-draft-2026-12-13`; baza 96e19f558363df92b292423226b8d571dfcf9ec7 (kandydat AP-12, PR #44 nadal otwarty). Nie modyfikować źródeł ALG ani kandydata PR #44. Przed aktywacją uzgodnić przekazanie ALG-16 i aktualną ITER6.

Źródło ALG-16 `9a550408185710ac8361c158683d2cd7cbcfe3c4`, zgodne z rejestrami DG-01 i E3 (34 dowody, 14 przykładów całego rozdziału, nie licznik AP-13). Historyczne dowody: audits/algebraic_geometry/2026-12-05-ALG-16-integration.md, audits/algebraic_geometry/2026-12-05-ALG-16-e3-dg01-skeptical-confirmation.md. Wykorzystano mapę 2026-12-11-AP-ALG-488-migration-map.md. Szkic początkowy 7fc9a98, po naprawach 4774c1d90b91abdc4c35ec9fccfe535d55657c47, blob 6e7096bf24dc48aec5d70413d32ae169a3bbefae. AP-03 fab27aff85f00ad8f51f064afce1b47192234ec9, AP-12 69bd7e6e8c49d3ebfa6166620f2310fed44ac02f; drugi z nich zależny od zakończenia PR #44.

## Zakres i kontrola naprawcza

| Etykieta zachowana | Zakres źródła | Naprawa/kontrola | R3 | S3 |
|---|---|---|---|---|
| ga:def:proj-veronese | 290–301 | jawny typ modułu nad S^(d), zgodność działania | do rewalidacji | do rewalidacji |
| ga:lem:proj-veronese-generation | 362–381 | d,n, m, typ generatorów, stopień zmiennych i zakres i | do rewalidacji | do rewalidacji |
| ga:def:proj-saturated-ideal | 434–449 | rozróżnienie nasycenia przez element i przez ideał; zakres m; suma mnogościowa | do rewalidacji | do rewalidacji |
| ga:def:proj-hilbert-function | 666–676 | jawny kontekst A i M, n nieujemne | do rewalidacji | do rewalidacji |
| ga:thm:proj-hilbert-series | 678–728 | kontekst oraz odsyłacz do Hilberta | do rewalidacji | do rewalidacji |
| ga:thm:proj-hilbert-polynomial | 730–770 | kontekst i konwencja przesunięcia | do rewalidacji | do rewalidacji |
| ga:cor:proj-hilbert-additivity | 772–790 | jawne A-moduły | do rewalidacji | do rewalidacji |
| ga:ex:proj-hilbert-hypersurface | 792–837 | zachowany rachunek, kwalifikacja odsyłacza ALG-16 | do rewalidacji | do rewalidacji |
| ga:lem:proj-graded-prime-filtration | 993–1022 | jawna filtracja, kwantyfikatory, anihilator, pełny algebraiczny argument pierwszości (z wcześniejszego dowodu ALG-16) i izomorfizm | do rewalidacji | do rewalidacji |
| ga:lem:proj-graded-noether-normalization | 1176–1224 | typ k-algebry, kwantyfikacja r, algebraiczna niezależność nad k | do rewalidacji | do rewalidacji |

Nowy akapit wprowadzający (gradacja pierścienia i modułu, jednorodność, homomorfizm, przesunięcie, ideał i iloraz, S_+) do odrębnej kontroli kompletności i odbioru kontekstu. Zachowano 10/10 etykiet donorów; łącznie 12 unikatowych etykiet, 6 proof (dosłownie identyczne z blokiem donora: 2), jeden historyczny przykład; rachunków nie przeliczano. Zmienione bloki nie oznaczają nowych niezależnych wyników. Terminologia: algebra/moduł z gradacją. Nie przyznano formalnego DK-01 ani nowego E3/DG-01. Nie wykonano CI/PDF/resolvera i nie nadano statusów w rejestrach. Kolejny krok: pojedyncza rewalidacja R3/S3 zmienionych jednostek i pełny odczyt nowego kontekstu, porównanie zakresów z dawcą, rozliczenie pozostałych zależności oraz mapa importerów przed aktywacją. Zachować 63 pozostałe etykiety ALG-16 i treść geometryczną; granice usunięć jeszcze nieuzgodnione.
