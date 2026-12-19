# AT-35 — audyt naprawczy sekcji 3–4

Data 09.12.2026. Baza 1462d4c71688de5937ea314971a1a32062134676; poprzedni blob 3f7b4bcf8c24cacf0e2258b3ad7887a180c3669a, nowy 9db2c95b9ab49db98ed662d69d91b68afff31b8f. Sekcje 1–2 i 5–7 identyczne bajtowo. Odczyt 7 dowodów i pozostałych jednostek zakresu, bez przykładów. R3/S3 według jednostek (naprawiono oznacza defekt wykryty i poprawiony, nie formalny PASS):

| Jednostka | R3 | S3 | Uzasadnienie |
|---|---|---|---|
| U18 EG/BG | bez defektu | naprawiono | Jawny rzut i topologia. |
| U19 Borel | bez defektu | naprawiono | Iloraz Hausdorffa, relacja, dziedziny. |
| U20 wiązka | bez defektu | naprawiono | Surjekcja, otwarte arkusze, odwrotność, nasycenie. |
| U21 kohomologia | bez defektu | naprawiono | Parametry i struktura algebry gradowanej. |
| U22 funktorialność | bez defektu | naprawiono | Złożenia, homotopie nad BG. |
| U23 działania specjalne | bez defektu | naprawiono | Współczynniki, trywializacja, pi1, źródło niezmienniczości. |
| U24 Serre | naprawiono | naprawiono | Pierścień Z[G] zgodny z AT-34, działanie bez zmiany znaku, filtracja, transport, źródło ogólnej zbieżności. |
| U25 konwencje kategorii | bez defektu | naprawiono | Odsyłacze do funktorów Hom i transformacji naturalnych. |
| U26 kategoria orbit | bez defektu | naprawiono | Typy i działanie. |
| U27 składanie | bez defektu | naprawiono | Jawna dziedzina, niezależność reprezentantów sprawdzona. |
| U28 diagram | bez defektu | naprawiono | Translacja na właściwym X. |
| U29 naturalność | bez defektu | naprawiono | Typy X,Y, sprawdzona wariancja. |
| U30 CGWH/lokalizacja | naprawiono | naprawiono | Wyjątek od Hausdorffa, definicje i domknięte equalizatory. |
| U31 Elmendorf | bez defektu | naprawiono | Konkretny argument z tw. 1 i wniosku, obie transformacje, zachowanie klas. |
| U32 systemy | bez defektu | naprawiono | Kwantyfikatory podgrup. |
| U33 reprezentowalne | bez defektu | naprawiono | Typy i składanie. |
| U34 Yoneda | bez defektu | naprawiono | Struktura grupy Nat, naturalność. |

Źródła: bezpośrednio odczytano obrazy stron 230–231 H.R. Miller, Lectures on Algebraic Topology, tw. 67.2 i omówienie 67.1, https://math.mit.edu/~hrm/papers/lectures-905-906.pdf; strony 275–276 A.D. Elmendorf, Systems of fixed point sets, tw. 1 i wniosek, https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/elmendorf-fixed.pdf. Hatcher, Prop. 4.21, potwierdzony wyciąg tekstowy; własności CGWH potwierdzone w https://www.math.uchicago.edu/~may/CONCISE/ConciseRevised.pdf oraz https://ncatlab.org/nlab/show/compactly%20generated%20topological%20space (pełny odczyt dodatkowych źródeł do stabilizacji). AT-07/12/34 i KAT-03/04/09 odczyt celowany, zgodność konwencji monodromii potwierdzona. Monolit archiwalny AT: brak trafień Borel/Elmendorf/kategoria orbit/Bredon; pełny globalny skan pozostaje otwarty. 

Kontrola strukturalna: {"sections":7,"proofs":21,"examples":7,"labels":64,"unique":true,"missing":[],"balanced":true,"external":23,"prefixUnchanged":true,"suffixUnchanged":true}. Bez CI/PDF, stabilizacji, aktywacji i zmian formalnych rejestrów. Następnie audyt naprawczy sekcji 5–6.
