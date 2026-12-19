# DA-14 — rozszerzona kontrola własności Dicksona i preflight formalnego odbioru

2026-12-09, DA-owner. Migawka ITER6 f61eec01698f2a5cda658340c258baac39da213d. Drzewo bez obcięcia: 7350 pozycji, 990 ścieżek .tex, 982 różne bloby TeX. Szkic DA-14: 3dfae85912a1897c2369879d1706028ee4ec437d, zgodny z planem i raportem 2026-12-09-DA-14-targeted-skeptical-DK-01.md. Wykonano rozszerzony celowany skan tekstowy, nie pełny grep drzewa.

## Skan kandydatów

Wyszukiwano Dickson, Gröbner/Groebner, antyłańcuch/antichain, nieporównywalność, porządek współrzędnościowy, componentwise, jednomianowy/monomial, well-quasi, podciąg niemalejący i frazy o skończoności elementów minimalnych. Odczytano 32 źródła TeX i 2 plany z przypiętego commitu. Poniżej zakresy oraz bloby dla odtwarzalności.

| Zakres | Bloby i wnioski |
|---|---|
| AA-09–14 | 8942c64cfaeb7bff5570e19f5d1052242afff12d, e7a13ad6524df53e714e6a92c4d5f7c3aa6e8690, b8c48771938d580e89fa2ee156f26ee61efec402, 4f9f42bcdb3a30bd310e38232a8977f7b9a58f7e, 8745f0b833ee65bba44655ce8f905f966d85a425, d84ca5e5115dc8455d5a306845e085b260f85e7e. Brak trafień. |
| AA-20–24 | 37e9f93732c701d71863747575da253328a4bdaf, c9149f14008f39de39246294cb03a69cc9fb2976, c87712ec3e972fa36b1d9f7bfc748eefdb8eec7f, c9487f8c6e9945cf403329eded4de3bfe7cf4785, dbdd0982e9f48fe6bb11ab5f34a2d2bb7baf9320. Trafienia dotyczą wielomianów symetrycznych i nieporównywalności ideałów pierwszych, nie Dicksona. |
| ALG-00–04 | 5da4153f9802f312fe4c2dc03408e3f5863beace, 4ec44141b30fb14f5920038d2b1f2737068cef99, 53508493c65c74c959ca3f40cacbbc91b28c7d09, 0c592cd50458d9d4b24101e242012de536a46bf3, ae439f8c70f08db07b339bf94118b71202a7ca52. ALG-01 w. 656–665 wyłącznie zapowiedź baz Gröbnera; pozostałe trafienia to nierozkładalne składowe, nieporównywalność ideałów i residua jednomianowe. |
| ALG-16,21,23 aktywne | 9a550408185710ac8361c158683d2cd7cbcfe3c4, a662663f7a7bdba2b60d75cf179a439001e70709, d2d1ce5a8eb8edcaa580bc49705aad5a5bc9. ALG-21 opisuje jednomianowe przekroje snopów, nie skończone antyłańcuchy wielowskaźników. |
| ALG-16,21,23 szkice | be2c6dc74a77c5958f813b2b8f46c142f45676f7, a0556f5ae3927c22fcba22ce0d280fba5a3a9bf5, 1ea1820d0509e6698f9c6d24161eb2278bea3f9c. Te same tematy, bez kandydata na wcześniejszy dowód. |
| LST-04,06,28 | 43bda2580d92a7ce782507ae1f3b63c07c4d7a7a, f1a34df14d9a1cea064a651b657fdf739dbdb757, 5df4256e45e73006a5e9f47b78e6a26138d1ad79. LST-06: odczytano konteksty w. 680–765 i 970–1070. Porządek współrzędny na P×Q, antyłańcuchy, dobre ufundowanie i indukcja; nie zawiera sformułowania skończoności zbioru elementów minimalnych w N_0^s. Samo dobre ufundowanie nie daje tej skończoności (nieskończony antyłańcuch jest dobrze ufundowany). |
| AM1-06,07; RP1-01 | f4719cef06416ff93dc5240b54610ffa682e562d, f9e23f4fff1c6f56e3aab607902115f3438ddfa3, b365294d91720c4df662d872b9dc71e1f1e863eb. Brak trafień. |
| Archiwa: algebra tensorowa, abstrakcyjna, homologiczna w sources/pl/differential_geometry_and_topology | 8051172b90a23a2d93f99ff47d9cad93b85db360, 2558bcd6ce5b11805f0e411806eba12d9f115665, 9f918fd2db4028facbcc4db9bd13744454261726. Brak trafień. |
| Archiwum ALG sources/pl/geometria_algebraiczna(1).tex | c5f95b2886cf1d27720af1cb501d85da04df4a9a. W. 2464 zapowiedź Gröbnera, pozostałe trafienia odpowiadają wspomnianym wyżej fragmentom aktywnym. |
| Plany ALG i AA | 564fe9f814112c62183d744938bab7d3a4e51b28, f891e038ed12eea87fba93ee9658d1f43a3e41ba. Brak wskazania alternatywnego właściciela Dicksona w trafieniach. |

Dodatkowo odczytano global_library_inventory.json (9961d8824e0bee009debaa99c4282d23ee219faf); brak trafień nazw Dickson/Gröbner/antyłańcuch/jednomian. Jest to katalog, nie pełny indeks jednostek. Nie powtarzano historycznych obliczeń ani kontroli DA-10 i DA-13; ich zakresy dla jednej derywacji już odróżniono od DA-14.

**Wniosek:** DA-14 pozostaje najlepiej udokumentowanym kandydatem na właściciela lematu, etykieta da:lem:partial-dickson. Nie znaleziono wcześniejszego równoważnego wyniku w sprawdzonym zakresie. LST-06 ma pojęcia bazowe, nie ten wynik; ALG-01 zapowiada przyszły materiał. Nie przenosimy lematu ani nie modyfikujemy obcego zakresu. Decyzja ostateczna pozostaje otwarta: brak checkoutu (git ls-remote: Could not resolve host: github.com), wyszukiwanie kodu GitHub nie przeszukuje przypiętego ITER6, limit liczby odczytów w jednej sesji wymusił podział celowanego skanu. Nie nadano PASS pełnemu skanowi 990 ścieżek. W checkoutcie wykonać git grep po aktualnym przypiętym commicie z wariantami hasła i semantycznie uzgodnić konteksty trafień zgodnie z preflight-02; nie ponawiać powyższych odczytów przy zgodnych blobach.

## Przygotowanie formalnego odbioru

- Aktualny szkic: 3dfae85912a1897c2369879d1706028ee4ec437d. Odczyt końcowej korekty: d jest jawnie liczbą pustych L_i, więc redukcja do przypadku s=1 ma jednoznaczne oznaczenia; odsyłacz prowadzi do istniejącej tezy wymiarowej. Zmiana czysto notacyjna, bez zmiany matematyki; wcześniejszy odczyt po zapisie zachowany. Nie uruchamiano od nowa 2+1 na pozostałym zakresie.
- Bloby zależności zgodne: DA-01 dfeac4c82e94cd144174d2f59a5c6f4cdd378ff0, DA-02 d6e54d234be6b40d971b64cdc09662ce69fe6ed6, DA-10 8dd3d9ad536941c2a633e160271c5019ab6e0885, DA-13 2b960ffc91f2c8053b036f096ecc952dd4e25b9f.
- 13 etykiet, 14 wystąpień odsyłaczy; 7 różnych lokalnych celów istnieje w szkicu, 5 różnych zewnętrznych celów to aa:def:differential-field, da:def:leader-rank-initial, da:thm:characteristic-reduced-criterion, da:st:differential-localization, da:thm:kolchin-ordinary-dimension-polynomial, odczytanych w poprzednim uzgodnieniu. To kontrola ręczna, nie wykonawczy resolver.
- books/pl/differential_algebra.tex, catalog/books.json i catalog/differential_algebra_manifest.json nadal obejmują 13 rozdziałów. Docelowy plik chapters/pl/differential_algebra/14-rownania-rozniczkowe-czastkowe-w-ujeciu-algebraicznym.tex nie istnieje. Przy integracji dodać DA-14 po DA-13, bez renumeracji; zachować 13 etykiet i pełny tytuł, ewentualnie skrócić tylko chaptermark. Następnie uzgodnić manifest, katalog, M/E, inwentaryzację i kanoniczny rejestr na aktualnym HEAD; formalne statusy po wymaganym CI/PDF.
- Dotychczasowy merytoryczny DK-01 16/16 i odbiory rachunków zachowane; nie powtarzać. Własność wyniku, resolver, odbiór techniczny i formalne wpisy pozostają otwarte. Nie aktywowano szkicu, nie zmieniono TeX, rejestrów ani infrastruktury, nie zlecano dodatkowego CI.

Następnie: uzyskać wykonawczy pełny skan źródeł (np. przez właściciela z checkoutem), rozstrzygnąć własność; równolegle niezależny odbiór istniejącego PDF DA-01–13 i przygotowanie integracji bez awansu przed bramkami. Nie powtarzać odebranych rachunków.
