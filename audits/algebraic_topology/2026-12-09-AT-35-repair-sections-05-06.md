# AT-35 — audyt naprawczy sekcji 5–6

Data 09.12.2026. Baza 9700001d85a61dccd4623f89f94bc17ce0e7be02; poprzedni blob 9db2c95b9ab49db98ed662d69d91b68afff31b8f, nowy a7226647ba0509b4240f19b6180b0d20bba211ef. Sekcje 1–4 i 7 identyczne bajtowo. Odczyt sześciu dowodów, czterech przykładów oraz definicji, faktu i wprowadzeń zakresu. R3/S3 według jednostek (naprawiono oznacza defekt wykryty i poprawiony, nie formalny PASS):

| Jednostka | R3 | S3 | Uzasadnienie |
|---|---|---|---|
| U35 kompleks zwykły | naprawiono | naprawiono | AT-05 tylko skończone CW, zastosowano rozszerzenie AT-06 i jawną różniczkę. |
| U36 system łańcuchów | bez defektu | naprawiono | Typy par i morfizmów. |
| U37 rozkład | naprawiono | naprawiono | Dowód sumy prostej dla nieskończonych CW przez skończone podkompleksy. |
| U38 tensor | bez defektu | naprawiono | Kwantyfikatory, typy transformacji. |
| U39 tensor reprezentowalny | bez defektu | naprawiono | Przeciwdziedzina homomorfizmu; sprawdzono obie odwrotności. |
| U40 kompleksy | bez defektu | naprawiono | Typy, stopnie ujemne, właściwe indeksy w d^2. |
| U41 grupy komórkowe | bez defektu | naprawiono | Zakres parametrów i orientacji; zachowane suma/iloczyn. |
| U42 niezmienniczość | naprawiono | naprawiono | Jawny znak operatora pryzmatu i niezależność wyboru przybliżenia. |
| U43 orbity C2 | bez defektu | naprawiono | Wariancja, sprawdzono H^2(BC2;Z)=Z/2 z AT-34. |
| U44 odcinek | bez defektu | naprawiono | Wskazano wyprowadzenie różniczki; ręcznie sprawdzono jądra, obrazy, surjekcje. |
| U45 Burnside | bez defektu | naprawiono | Zbiór generatorów, relacje. |
| U46 baza orbit | bez defektu | naprawiono | Typ H, klasy sprzężoności, sprawdzono odwrotne homomorfizmy. |
| U47 punkty stałe | bez defektu | naprawiono | Jawny homomorfizm po rozszerzeniu skalarów; macierz trójkątna i przekątna poprawne. |
| U48 A(C2) | bez defektu | naprawiono | Ustalono generator grupy; sprawdzono t²=2t i obraz parzystości. |
| U49 Mackey | bez defektu | naprawiono | Typy produktu włóknistego. |
| U50 restrykcje/transfery/sprzężenia | bez defektu | naprawiono | Jawne złożenia z właściwymi dziedzinami. |
| U51 podwójne warstwy | bez defektu | naprawiono | Bijekcja orbit i rozkład identyczności po addytywności. |
| U52 przykład A(-) | bez defektu | naprawiono | Zbiór generatorów, addytywność, indukowane zbiory i identyfikacja włókna. |

Źródła: odczytano AT-05 (42ddcff91f02a599ad1d6c18f847254cea8a827f), AT-06 (lem:zwartosc-cw-pi i następujące rozszerzenie do dowolnych CW), AT-34 (c40d47af6909530992eb90251f72a8f6949217b8), AA-03 (11b4178f0c6a9959a97d7f23799c1a45c0f58a95). May 1996 I.4 potwierdzono bibliograficznie (https://doi.org/10.1090/cbms/091); pełny odczyt tego paragrafu pozostaje otwarty. Zamiast polegać na samym cytacie, rozpisano operator pryzmatu; względne przybliżenie z I.3.4 pozostaje wynikiem zewnętrznym. Archiwalny monolit AT: brak trafień Bredon/Mackey/Burnside w rozpatrywanym znaczeniu. Pełny globalny skan pozostaje otwarty.

Kontrola strukturalna: {"sections":7,"proofs":21,"examples":7,"labels":64,"unique":true,"missing":[],"balanced":true,"external":24,"prefixUnchanged":true,"suffixUnchanged":true}. Liczba lokalnych operacji modyfikujących: 26. Bez CI/PDF, stabilizacji, aktywacji i zmian formalnych rejestrów. Następnie audyt naprawczy sekcji 7.
