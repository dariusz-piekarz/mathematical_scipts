# AT — globalna spójność po scaleniu PR #64 (14.12.2026)

Przypięta wersja produkcyjna eda081524b3c2e5f2345677a2951de081ccf5ef7, PR #64 potwierdzony jako merged; head 7c233b5be97d51feeb977c5d927b3cbdc010bdc7. Odczyt AGENTS, planu, katalogu i czterech rejestrów; historycznych E3/DG-01 nie resetowano. Nie wykonano ponownego audytu matematyki ani kompilacji. Porównanie a74c61b4d50545bc5ffe83df03673ee28b2feb79 → merge wykazało jedynie raporty AT/RTPC, rejestry, plan, przywrócony marker i usunięcie tymczasowego wrappera CI; brak zmiany źródeł i produkcyjnego workflow kompilacji.

## Dowody wykonawcze
- PR #64: 49405027300 (standards, routing i resolver zakresowy), 49405028279 (zwartość ciągowa), 49405027153 (gradacja), 49405027617 (AZ1) — 4/4 PASS.
- CI 49400451999, job 152048520743: 37 rozdziałów, 40 źródeł, 86159 wierszy, 447 dowodów, 58 rysunków, 963 unikatowe etykiety, 1866 odsyłaczy lokalnych, 3 moduły wspólne, 0 błędów, 1 ostrzeżenie, 0 identycznych akapitów między rozdziałami; 9/9 testów audytora i 221/221 regresji, PDF 883 strony, trzy kompilacje. Oględziny 229 stron AT-21–31 udokumentowano w raporcie central-final-technical-reconciliation.
- Job 152048520211: resolver 2121 wychodzących i 78 przychodzących odsyłaczy; 0 błędów i 0 niekwalifikowanych zewnętrznych odsyłaczy do ręcznej oceny. Nie zastępuje semantycznego grafu zależności.
- Ostrzeżenie AT-33:383: słowo Dual jest częścią oryginalnego tytułu pracy Milnora The Steenrod Algebra and Its Dual. Nie zmieniać cytowanego tytułu.
- Powtórzenie nazwy „Reguła Leibniza”: AT-08:335 prop:at-singular-cup-leibniz dotyczy kołańcuchów singularnych na przestrzeni topologicznej; AT-11:161 prop:kubek-leibniz-16 dotyczy uporządkowanego kompleksu symplicjalnego. Różne modele i założenia; samo powtórzenie tytułu nie jest zbędnym duplikatem.

## Zgodność rejestrów
W katalogu oraz w inwentaryzacji, rejestrze kanonicznym, E i M obecne te same 37 ścieżek. Historyczne E3 i M verified 37/37. Odczyt rzeczywistego SHA źródła każdego rozdziału na przypiętym commicie: 37/37.
- Aktualny blob zgodny z polem source_blob inwentaryzacji (lub blob przy braku source_blob): 18/37. Rozbieżności: AT-00–15, AT-20, AT-35–36.
- Aktualny blob równy reviewed_blob w obu rejestrach E/M: 15/37 (AT-16–17, AT-21–32, AT-34). Rozbieżności: AT-00–15, AT-18–20, AT-33, AT-35–36 (22). To rozbieżności dowodów/wpisów, nie 22 potwierdzone błędy matematyczne.
- Kanoniczne pola CI: 26 pass, 3 stale (18–20), 8 unknown (00–02,04–07,10). PDF: 16 pass, 10 in_progress, 3 stale, 8 unknown. Nie utożsamiać historycznych pól ze zweryfikowanym dowodem na aktualnym blobie.

### Rzeczywiste bloby 22 pozycji wymagających uzgodnienia
| AT | Aktualny SHA |
|---|---|
| 00 | 2295d523188174bec9bf3b1a1b37933cb2f1f229 |
| 01 | be4bbef428226b18de40264f31f5a3c4d09b067b |
| 02 | 251d08b192459f5ffda32a23121a8062f26c78b0 |
| 03 | 0d9e32a21c87f5f4e3d8f76cef84a17d073f427b |
| 04 | 2f9c415001ae94d1a5b61d542f3aa7733f178f40 |
| 05 | 48b0cbe63af983517b750df1fcc5d74f3963be95 |
| 06 | 39c91f05c6c841b0e85e7709ea35c574ad8b629c |
| 07 | 219564f485aa8370427054f4be40b0207358a199 |
| 08 | b804bb787655339604ffc691a851e3fb10d7ae54 |
| 09 | 192dfb2f4a49c1b71e6f512dd7e37a0343ffd39a |
| 10 | a435e431c326dbfb45909d91c86e474ca650fc72 |
| 11 | 86ce39eb155ae126f3da4c4a03d806e0618a2f0a |
| 12 | 95730bb12bdb14b252d32964bdc4dbc3aa5f0923 |
| 13 | baa937f791cd4c54ee310d1b652bb2758e280c6f |
| 14 | 29dafc67bd825c449fc2b59ee54174ce25254379 |
| 15 | d2bca73c5cf9b4baad4a88e0bb2e97e7edffb312 |
| 18 | 035e1078b7bd795dbb4dbaa97c7795a6d2f7cf0d |
| 19 | 16c7daa329e9b9d2b30f7e5c58a882565fbf319a |
| 20 | c2658d3e3a0e64260bdfc3b9712668fdafeb7ddb |
| 33 | 9bd15bcfb938e0bcf82970ec9e173ac5a2b79a6d |
| 35 | c94d9d81688920c0568b2a5acc488a4bf531c6a1 |
| 36 | c15affe2e61def678bb5c844dd82b145e843ea3b |

Wstępne porównania pełnych tekstów historyczny reviewed_blob → aktualny: AT-00 różni się wyłącznie jednym zdaniem o zakresie rozdziałów 32–36 i dodatku 31; AT-01 ma m.in. dopisaną definicję podprzestrzeni, AT-03 ma m.in. doprecyzowanie typów i ilorazu w opisie homologii, AT-33 m.in. zmianę terminologii włączenia. Ostatnie trzy porównania nie stanowią pełnej klasyfikacji wszystkich różnic. Nie oznaczono rewalidacji jako PASS.

## Punkt wznowienia
Integracja PR #64 zakończona, struktura i resolver całego tomu PASS. Globalna spójność pozostaje otwarta: najpierw uzgodnić 22 różnice źródłowo-rejestrowe z istniejącymi lokalnymi raportami i dokładnymi blobami, w tym 19 wpisów inwentaryzacji; wykorzystać zgodny CI/PDF i brakujące dowody oględzin zamiast kompilować ponownie. AT-00 ma rozliczoną deltę tekstową do formalnego zapisu. Następnie rozliczyć rzeczywiste zależności logiczne, archiwa i ręczną przeglądarkę oraz semantyczne duplikaty. Nie otwierać niezmienionej matematyki, E3/DG-01; brakujące dowody lub istotna zmiana tylko w dotkniętym zakresie. Nie zmieniono źródeł, statusów ani cudzych przydziałów. Właściciel technicznego uzgodnienia: centralny odbiór AT.
