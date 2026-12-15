# AT — uzgodnienie dowodów lokalnych AT-05–12 i odbiór PDF AT-05–07 (15.12.2026)

Przypięte wejście ffd0d6c776ad6c7c77470f28badad51139ecf5a4. Odczyt planu, AGENTS, rejestrów i raportów końcowych. Źródła AT zgodne z drzewem po PR #64; równoległe zmiany RTPC zachowano. Bez ponawiania matematyki, E3/DG-01, resolvera i kompilacji.

## Łańcuch odbiorczy
AT-05–07: plan lokalny, sekcja 8 i domknięcie AT-05 (48434bebe527769e583c2d605df79e6a71fff340), sekcja 7 i domknięcie AT-06 (42e39de0cceada203215dd6a029598e215e1d898), sekcje 5–6 i domknięcie AT-07 (e3669a6d221c6c4ecfe6a305538c4b62e473c2fe). AT-08–12: raporty 2026-12-10-AT-08-DK01-section-06-final.md, 2026-12-11-AT-09-DK01-section-10-part-02.md, 2026-12-11-AT-10-DK01-sections-07-08.md, 2026-12-11-AT-11-DK01-local-close.md i 2026-12-11-AT-12-DK01-local-close.md. 70/70 sekcji według tych istniejących odbiorów.

| AT | Blob odbiorczy | Aktualny blob | Sekcje | Wiersze lokalne → aktualne |
|---|---|---|---:|---:|
| 05 | 8e5558ec03ae8327dd58ee6bb9735f5e85077370 | 48b0cbe63af983517b750df1fcc5d74f3963be95 | 8/8 | 2153 → 2153 |
| 06 | 39c91f05c6c841b0e85e7709ea35c574ad8b629c | 39c91f05c6c841b0e85e7709ea35c574ad8b629c | 7/7 | 3471 → 3471 |
| 07 | aa06b17f46414564f46c62af082f776de4fc95c6 | 219564f485aa8370427054f4be40b0207358a199 | 6/6 | 1450 → 1452 |
| 08 | b804bb787655339604ffc691a851e3fb10d7ae54 | b804bb787655339604ffc691a851e3fb10d7ae54 | 6/6 | 2717 → 2717 |
| 09 | 192dfb2f4a49c1b71e6f512dd7e37a0343ffd39a | 192dfb2f4a49c1b71e6f512dd7e37a0343ffd39a | 10/10 | 4844 → 4844 |
| 10 | f51199297a4df4b70f936b48cd915af26b470f15 | a435e431c326dbfb45909d91c86e474ca650fc72 | 8/8 | 1993 → 1993 |
| 11 | 4c4a830b2bc41709e603cf265f570d8fad03b64f | 86ce39eb155ae126f3da4c4a03d806e0618a2f0a | 13/13 | 5900 → 5901 |
| 12 | 66fc5774640b0e98dd7d554b8dc5bb312d1ca092 | 95730bb12bdb14b252d32964bdc4dbc3aa5f0923 | 12/12 | 3122 → 3124 |

Porównanie pełnych tekstów w kolejności wierszy: AT-05 linia 1816 pojedyncza zamiana tensorowania; AT-07 linie 1373–1378 rozbicie ciągu przez gathered, te same strzałki i stopnie; AT-10 linia 1641 jedna zamiana tensorowania; AT-11 sześć zamian terminologicznych i rozbicie dwóch krótkich ciągów dokładnych na gathered (stare 2140–2144); AT-12 rozbicie homomorfizmu łączącego w 1246–1248 i dwie grupy terminologii iloczynu tensorowego w 1839–1848. Reszta wierszy w tej samej kolejności, bez zmiany matematyki, dowodów i przykładów. AT-06/08/09 identyczne bloby.

## Zależności AT-05–07
Porównano drzewa Git z wymienionych trzech commitów odbiorczych z przypiętym aktualnym drzewem oraz jawne ref/eqref/atlasref. AT-05: AT-03, AT-04, DG-08, DG-20 identyczne. AT-06: AT-03, AT-04, GT-03, DG-09, DG-20 identyczne; AT-05 zmienił wyłącznie pojedynczy wiersz terminologii. AT-07: AT-01, AT-02, AT-04, AT-06, GT-03, AA-03 identyczne; AT-05 delta terminologiczna; AT-12 210ed4d182674e71aeb68eec185a7ada77f049da → 95730bb12bdb14b252d32964bdc4dbc3aa5f0923, odczytano pełne sformułowania thm:serre-general-v6 i lem:serre-mappingpath-v6 na obu blobach i końcową zapowiedź AT-07. Zachowano hipotezy surjektywności, łukowej spójności, skończonego wymiaru CW i typu CW włókien, E2, różniczki oraz filtrację; doprecyzowano naturalność względem map komórkowych i typ transportu. AT-07 wyraźnie ogranicza zapowiedź dowodu do tych hipotez, nie korzysta z twierdzenia w swoich dowodach. Nie jest to pełny graf niejawny.

## Technika
Istniejący CI 49400451999, resolver i globalne joby success; artefakt 16812924156, PDF 883 strony. Fizyczne AT-05 64–87 (24), AT-06 88–121 (34), AT-07 122–137 (16). Render PyMuPDF 0,50x i oględziny pięciu montażów: 74/74 stron, brak widocznych dużych obcięć, nałożeń i uszkodzonych rysunków. Krótkie zakończenia rozdziałów nie są pustymi stronami. AT-05–12 (64–314, 251 stron) kontrola tekstowa: zero pustych stron i zero U+FFFD. Nie zastępuje oględzin AT-08–12 (177 stron), ani wykonawczych testów interaktywnych.

## Decyzja
Zapisano dowody i trzy pola PDF w rejestrze kanonicznym. Próba atomowego zapisu wszystkich czterech rejestrów została przerwana błędem h2, nie awansowano reviewed_blob E/M. Dalsza kolejka: formalizacja AT-05–07, AT-08–12 strony 138–314 oraz zależności z planu/raportów, w szczególności AT-08 → AT-09, AT-09 → AM2, AT-10 → AT-11/30, AT-12 → aktualne bloby. Nie zmieniano źródeł, przydziałów ani cudzych wpisów. Pełny graf niejawny, archiwa, ręczna przeglądarka odrębnie.
