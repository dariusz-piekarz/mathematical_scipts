# RTPC global S — etap 6: archiwum AF i interfejsy dowodowe (16.12.2026)

Baza `c7438adaf8bd1d782f55c1541f177f47801273fe`, ITER6. Kontynuacja [etapu 5](2026-12-16-RTPC-global-S-CAL-archive-05.md). Obowiązuje skrócony tryb z AGENTS.md. Wyłącznie uzgodnienie istniejących źródeł i dowodów; bez nowych kompilacji, resolvera ani ponawiania E3/DG-01/S3/R3.

## 1. Wycofane źródła AF

Odtworzono pełne rzeczywiste pliki z rodziców commitów usuwających AF-14, AF-15, AF-15A i AF-15B, nie z dawnych raportów. Porównanie z 52 aktywnymi źródłami RTPC, AM2, FSG i FA, z przypiętej podstawy:

| Rozdział archiwalny | Rodzic usunięcia | Blob | Odnalezione etykiety | Bieżące źródła |
|---|---|---|---:|---|
| AF-14 | `9f6f24a51cb7e8b5671a07722579404d736bc6e7` | `9e2b7939928bd774109e134666f4f8c5a8c737ce` | 36/36 | RTPC-17 (36) |
| AF-15 | `a763714c60fb5a3e3537bc0daef4d52221c49b83` | `96bb89dc2e8bc2b262c3aacb0fa9761d808b47d4` | 25/25 | RTPC-18 (25) |
| AF-15A | `98d171dd16947ca32a6ef0866dac6e2269468ebc` | `eabd1f10b1ec46c0378eb8c49c476afd3d51b9ff` | 18/18 | RTPC-21 (18) |
| AF-15B | `cb345d0aaac79475cd2f143b2c05dc6c2ab40305` | `3ce034449f7298dd37e0e328a8e2b7a5749bf3d3` | 118/118 | RTPC-22 (18), RTPC-23 (13), RTPC-24 (4), RTPC-25 (11), RTPC-26 (6), RTPC-27 (44), RTPC-28 (22) |
| Razem | | | 197/197 | wyłącznie RTPC |

197 różnych etykiet, zero braków i powtórzeń w zbiorze porównawczym. Nie przenosić ich ponownie do FSG na podstawie historycznej wersji planu. Właścicielami są RTPC-17/18/21–28. Rezultat rozlicza fizyczne cele, nie jest automatycznym dowodem równoważności wszystkich treści.

### Kontrola fragmentów przepisanych i bez etykiet

Przesiew pięciowyrazowy (akapit >=35 słów; po usunięciu składni TeX) wyznaczył 4/40, 17/30, 0/27 i 36/225 akapitów o pokryciu <35%, odpowiednio dla AF-14/15/15A/15B. W tych liczbach są również bloki etykietowane i przepisane dowody, więc nie są to liczby brakujących twierdzeń. Celowany odczyt:

- AF-14: RTPC-17 w. 65–, 92–, 160–, 493– zachowuje rzeczywistą implikację Fréchet–Gâteaux, jednostajną kontrolę kierunkową, kontrprzykład z parabolą oraz twierdzenie o ciągłej pochodnej Gâteaux, w ostatnim przypadku także dla niezupełnej dziedziny unormowanej. Nie odtwarzać dowodów ze starego pliku.
- AF-15: RTPC-18 ma pełne jednostki o wieloliniowości (w. 17), klasach C^m i wyższych pochodnych (107), hesjanie (250), szeregu Neumanna (551), grupie odwracalnych operatorów (605), twierdzeniach lokalnych (813–832, 1022), pochodnych odwracania (1754) i eksponenty (1859), przykładzie nieprzemiennym (2047) oraz ograniczeniach hipotez (2086). Modyfikacje konstrukcji i dowodów nie oznaczają utraty wskazanych jednostek.
- AF-15A: 18/18 etykiet w RTPC-21, brak akapitu (w przyjętym progu) o niskim dopasowaniu. Nie mylić tego archiwum ze szerszym AM2-26 (wektorowa całka Riemanna); ujawnione wcześniej luki AM2 pozostają oddzielnym zadaniem.
- AF-15B: rozdzielenie struktur jest faktyczne. RTPC-22 w. 386– zawiera zupełność przestrzeni Bochnera, RTPC-23 w. 344– jednoznaczność i liniowość Birkhoffa. RTPC-25 w. 274–315 zawiera topologiczne kryterium Pettisa, a dowód odwrotny korzysta z kanonicznego twierdzenia o dualu topologii słabej FA-08::thm:slaby-dual (zamiast rekonstruować je lokalnie); uwaga o refleksywności w w. 606–. RTPC-27 ma dokładną półwariację (w. 964–), ogólną półwariację i jej ciągłość z góry (1070–1138), kontrprzykład jednopunktowy e_n dla zbieżności skalarnej (2240–), hierarchię i silną mierzalność Pettisa (2609–, 2676–), jądro półnormy q (3355–3486), brak zupełności z szeregiem Rademachera (3755–3845), Fubiniego Gelfanda (4279–) i warunki na przekroje (4805–, 4986–). RTPC-28 w. 2518–, 3057– zachowuje dominację pochodnych parametrycznych i zerowy ślad Sobolewa. Nie zidentyfikowano utraty tych konkretnych wyników ani wskazanych przykładów. Dawne odsyłacze ME-30 pozostają historyczne.
- Wybrane pozostałe fragmenty AF-15B o niskim dopasowaniu (m.in. warunki produktowe, argumenty graniczne w półnormach) nadal wymagają porównania semantycznego, jeśli nie zostały już rozliczone w dotychczasowych audytach RTPC; nie uznawać testu tekstowego za pełny audyt matematyki.

## 2. Interfejsy dowodowe niejawne i częściowo jawne

Przesiew wszystkich 29 aktywnych rozdziałów: nazwy twierdzeń wewnątrz środowisk proof, następnie odczyt kontekstu i rzeczywistego celu u właściciela. Wiersze poniżej grupują wystąpienia tego samego wyniku (uwzględniono również przypadki, gdy odsyłacz jest dopiero w następnym wierszu, lub w wcześniejszej części tego samego dowodu; nie zaliczamy ich podwójnie jako brak jawnego odsyłacza).

| Odbiorca (wiersze i/lub jednostka) | Wynik właściciela | Rozliczenie |
|---|---|---|
| RTPC-03 w.184 | ME-14::thm:riesz-fischer-14 | jawny w następnym wierszu; L^1 |
| RTPC-04 w.177, RTPC-28 w.1066 | LST-26::thm:choice-zorn | porządek rodzin rozłącznych i porządek klas mod zbiory zerowe; w obu konstrukcjach sprawdzony warunek ograniczenia górnego łańcucha, także pustego |
| RTPC-10 w.256, rtpc:thm:ls-decomp | ME-17::thm:lebesgue-decomp-finite-17, ME-18::thm:RN-finite-18 | obie dodatnie części miary skończone; odejmowanie |
| RTPC-10 w.309, rtpc:thm:ls-ibp | ME-12::thm:fubini-12 | ograniczona borelowska funkcja, skończone miary; dodatnie i ujemne części |
| RTPC-13 w.1487 | lokalne uzasadnienie Diniego | bezpośrednio rosnące zbiory otwarte pokrywające zwarty przedział; bez wymogu nowego właściciela |
| RTPC-17 w.340, lem:ftc-banach14 | AM1-22::ma1:thm:lagrange | rzeczywista skalaryzacja; ciągłość na odcinku i różniczkowalność wewnątrz |
| RTPC-17 w.688,707, thm:scalar-curve-derivative14 | FA-10::cor:uniform-boundedness | dwa zastosowania; pierwsze jawne, drugie do przestrzeni Banacha Y; rodziny punktowo ograniczone |
| RTPC-17 w.848; RTPC-28 w.1005,1193; RTPC-29 w.396 | FA-06::cor:dual-separates | rozdzielanie punktów przez funkcjonały; nie zastępuje mocniejszego założenia o różniczkowalności normowej |
| RTPC-18 w.813,832 | argument kontrakcji w tym samym dowodzie | domknięta kula jest zupełna; nie jest to brakująca zależność zewnętrzna |
| RTPC-19 w.277, RTPC-20 w.626, RTPC-21 w.270; RTPC-25 w.312 | FA-06::cor:norming / cor:dual-separates | cele jawne w sąsiednich wierszach; w RTPC-25 także FA-08::thm:slaby-dual |
| RTPC-22 w.397 | ME-14::thm:minkowski-14 | skalarne nieujemne normy różnic w L^p, odrębne oszacowanie p=∞ |
| RTPC-22 w.526; RTPC-27 w.4361,4805 | ME-12::thm:completed-product-fubini-12 | zupełne skończone miary czynników oraz produkt uzupełniony; stosowanie do normy/modułu lub indykatora |
| RTPC-27 w.1070,1100, rtpc:thm:general-semivariation | FA-06::cor:norming | równość normy z supremum po kuli jednostkowej dualu |
| RTPC-27 w.2065,2169 | nierówność Markowa | wprost wyprowadzona przez całkowanie na zbiorze przekroczenia progu |
| RTPC-27 w.4986, rtpc:thm:gelfand-section-countable-test | ME-08::thm:fatou | nieujemne moduły ewaluacji, mierzalność z wybranych przeliczalnych przekrojów |
| RTPC-28 w.275,442,512,1170,1343 | ME-18::thm:RN-finite-18 i thm:RN-complex-18 | miary skończone, skalarne współrzędne oraz miary dominujące, odpowiednia bezwzględna ciągłość |
| RTPC-28 w.351–352 | FA-13::lem:bessel13 i nierówność trójkąta normy euklidesowej | skończona rodzina ortonormalna; nie jest to Minkowski w przestrzeni Bochnera |
| RTPC-28 w.414, thm:rnp-hilbert15b | FA-09::cor:alaoglu-norm, refleksywność Hilberta | zupełność L²(μ;H) z RTPC-22, a z refleksywności identyfikacja kuli z kulą podwójnie sprzężonej; słabo zbieżna podsieć, nie zakładamy metryzowalności kuli |
| RTPC-28 w.2928,3007,3088 | ME-14::thm:holder-14 | normy pochodnych Sobolewa i funkcja charakterystyczna odcinka; rozłączne przypadki końcowych wykładników |

Dodatkowo odróżniono wewnętrzne użycia lematu Cousina w RTPC-04/05/11 oraz regularnego lematu w RTPC-15, lokalny Pettis o mierzalności w RTPC-22 i wyniki Fubiniego dla Pettisa w RTPC-27. Nie generować sztucznej krawędzi do innego skryptu tylko z powodu nazwiska.

Dla 17 wskazanych zewnętrznych celów (Zorn, rozkłady, RN, Fubini, Lagrange, Banach–Steinhaus, dwa wnioski HB, Minkowski, Fatou, Hölder, Alaoglu, Bessel, dual słaby) odczytano tezy i bezpośrednie dowody. Brak jawnej krawędzi powrotnej do RTPC w tych dowodach; nie jest to jeszcze rozliczenie wszystkich przechodnich cykli. Aktualne bloby właścicieli:

- chapters/pl/functional_analysis/06-twierdzenie-hahna-banacha-i-ciagly-dual.tex: `4979dd42f42c84bc97491a79baff40933fc080a5`
- chapters/pl/functional_analysis/09-banach-alaoglu-krein-milman-i-topologia-mackeya.tex: `2a631405cb1440018041234409f45e69b244626e`
- chapters/pl/functional_analysis/10-przestrzenie-beczkowe-i-bornologiczne-twierdzenie-banacha-steinhausa.tex: `b274553bd95a29c9ef8ee594b1460a25a1951c81`
- chapters/pl/functional_analysis/13-przestrzenie-hilberta-reprezentacja-riesza-i-formy-poltoraliniowe.tex: `a929412e3ed8784163d6fd3101c468d518a836a3`
- chapters/pl/mathematical_analysis_i/22-twierdzenia-o-wartosci-sredniej.tex: `7144941f847ae2510419857f52b5ae1d08f55477`
- chapters/pl/measure_theory/08-twierdzenia-graniczne-dla-calki-lebesguea.tex: `f3b6b0a687891c507585dabd9738ef8acad83c7b`
- chapters/pl/measure_theory/12-miary-produktowe-twierdzenia-tonellego-i-fubiniego.tex: `f19810777ce1c0780a1ccb53636b76199a9ffa0f`
- chapters/pl/measure_theory/14-przestrzenie-lp-i-ich-podstawowe-wlasnosci.tex: `c7ece146b5628eb7211b52f8d1d39d64ebaeb1e5`
- chapters/pl/measure_theory/17-bezwzgledna-ciaglosc-osobliwosc-i-rozklad-lebesguea-miar.tex: `055bac887817f29c183970646777a497e22271d9`
- chapters/pl/measure_theory/18-twierdzenie-radona-nikodyma-i-pochodne-miar.tex: `e009b08a5d480c55402cbf29d717e9c74805d26a`
- chapters/pl/logic_and_set_theory/26-aksjomat-wyboru-i-jego-rownowazne-postacie.tex: `a67f45006dcf0a40cdb5d8b7b6f7b7d2947fa4d2`
- chapters/pl/functional_analysis/08-pary-dualne-i-topologie-slabe.tex: `67410e35c027ac20b360fe4f11a54a8a2122ae73`

## 3. Status i następne działanie

Archiwum CAL (374 etykiety) i archiwum AF (197 etykiet) rozliczone na poziomie fizycznych celów. Wybrane nieetykietowane interfejsy AF rozliczone merytorycznie. Nie stwierdzono potrzeby odtworzenia wskazanych fragmentów AF. Pozostaje rozliczyć historyczne AM1-36–43, ME-30/32 oraz rozstrzygnąć konkretne uzupełnienia z AM2-26, a także dokończyć weryfikację przechodnich zależności dowodowych. Nie nadano globalnego S PASS, nie zmieniono rejestrów i nie uruchomiono CI/PDF. Dotychczasowy odbiór techniczny pozostaje 29/29 w niezmienionym zakresie.
