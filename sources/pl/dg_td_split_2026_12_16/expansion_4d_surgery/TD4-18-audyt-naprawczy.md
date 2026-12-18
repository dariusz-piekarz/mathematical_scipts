# TD4-18 — pojedynczy audyt naprawczy (18.12.2026)

- Baza odczytu `fd6206752a8e64cc8657e3e9999449d5f21a306a`, baza zapisu `c78271734d365d2e1f4a5aa33160104277edba47` (delta HA-12, bez kolizji z TD4 i 23 przypiętymi źródłami). Blob przed `8b3662019acbfa1b1c01612d1c2a274a279b0c9d`, po `3e86c95f5bc3abe0cc4a877453087d090d70bc8b`.
- Cały rozdział: 7/7 sekcji, 25/25 jednostek, 15/15 dowodów, 3/3 przykłady, tekst ciągły. Wprowadzono doprecyzowania bez nowych jednostek; wszystkie dawne etykiety zachowane. 1089 wierszy (+88).
- Źródła zewnętrzne: ponowna celowana weryfikacja AY (Def. 2.1–2.3, Uw. 2.4, Tw. 2.5 i 3.4, Lem. 2.7–2.8), Matveyeva/Kirby'ego (dekompozycja i addendum D), Gompf Def. 1.1, Kosanović–Orson–Powell–Ray–Ruppik (Tw. 2.8, 2.11–2.12 oraz Wn. 4.3). Zewnętrzne wyniki nie są uznane za dowody własne; diagramy literaturowe nie zostały zrekonstruowane. Zgodność zakresów teoretycznych, bez osobnego audytu E3/DG-01.

| Etykieta | Odczyt i naprawa |
|---|---|
| `def:td4-cork-reglue` | Jawne kołnierze, zgodność orientacji, konwencja g∘f. Uzupełniono dwustronność brzegu. |
| `st:td4-cork-boundary-homology` | Dualność PL i LES dają H3=Z, H2=H1=0, H0=Z; zdefiniowano Y w komentarzu. Nie wnioskować o π1. |
| `thm:td4-cork-reglue-invariants` | Sprawdzono iloraz van Kampena, znaki MV w H0, χ(A)+1. Jawna inkluzja j i naturalność dualności względnej dla izometrii form przez parę (X_f,C), iloczyn kubkowy i kapowy. |
| `st:td4-cork-extension` | Mapy na ilorazach i odwrotność F^{-1}; dopisano korektę kołnierza H∘F, zapewniającą gładkość. |
| `def:td4-cork` | Warunek względny, inwolucja i przedłużenia; odróżniona konwencja Steina. |
| `cor:td4-cork-homeo` | Homeomorfizm oraz brak dyfeomorfizmu identycznego na A; poprawna mapa brzegowa τ. |
| `def:td4-plug` | Doprecyzowano zwartą spójną dziedzinę Steina, orientację i brzeg; skuteczność zależna od osadzenia. |
| `st:td4-mazur-contractible` | Poprawiono przecięcie krzywej dołączenia ze sferą pasa w brzegu (nie z samym współrdzeniem); prezentacja cykliczna, kompleks i Whitehead. |
| `st:td4-cork-dot-zero` | Warunki framin­gów, liczba splecenia, H1 przez meridiany i długości; symetria nie dowodzi nieprzedłużalności. |
| `thm:td4-akbulut-w1` | Zewnętrzne Uwaga 2.4, Tw. 2.5(1), Uwaga 2.6(1), Lem. 2.7–2.8 AY; nie utożsamiać wszystkich diagramów z W1. |
| `st:td4-cork-witness` | Dopisano pełne dane C⊂Int D, składową sklejenia przy brzegu D i relatywny argument. |
| `thm:td4-cork-decomposition` | Matveyev/Kirby, wymiar 5, końce zamknięte jednospójne, produkt i uzupełnienie D o inwolucji; sprecyzowano części kowymiaru 0. |
| `cor:td4-cork-from-h` | Spójność A_i, typy g_i, Φ, Ψ; g'=Φ^{-1}g_1Ψ, τ=g_0^{-1}g', brak przedłużenia. |
| `thm:td4-cork-top-extension` | Wynik zewnętrzny Freedmana, Gompf Def. 1.1 i objaśnienie; orientacja. |
| `cor:td4-cork-effective-h` | Wniosek z dekompozycji i przedłużenia TOP; Wall przez izometrię form, poprawiono autorstwo opracowania zbiorowego. |
| `st:td4-plug-forms` | Rozwinięcie kwadratów zgodne współczynnikowo; dla a≠0 ≥3, dla a=0,b≠0 ≥2; brak −1. Dodatkowa regresja 68750 przypadków. |
| `prz:td4-plug-w12` | B_+ dla m=1,n=2: parzysta, B_- nieparzysta. Powiększenia można odsunąć od brzegu kołnierzem. Zewnętrzne Lem. 2.7(3), 2.8(3), Tw. 3.4(1–2). |
| `def:td4-gluck` | Ustalona parametryzacja normalna, obroty i zachowanie orientacji; nie twierdzimy niezależności bez odczytu klasyfikacji map brzegu. |
| `st:td4-gluck-boundary` | π1 przez rzut; H0–H3 generatory i orientacja. |
| `thm:td4-gluck-groups` | Jawna silna deformacja na A, van Kampen; zapisano dokładny krótki ciąg i rozszczepienie przez wolność ker d_{i−1}. Izomorfizmy niekanoniczne. |
| `prz:td4-gluck-product` | Ustalony N z półkulą wokół q; stopień funkcji sklejającej SO(2), sekcja o kwadracie ±1 vs forma hiperboliczna. |
| `cor:td4-gluck-s4` | Hurewicz kolejno 2,3,4, reprezentant generatora i homologicza wersja Whiteheada. Oddzielono zewnętrzny wynik TOP Freedmana od DIFF. |
| `st:td4-gluck-nonextension` | Sprzeczność parzystości, również przy zmianie znaku orientacji. |
| `st:td4-gluck-double-twist` | Podniesienie pętli 4π, gładka homotopia, odróżnienie parametru izotopii L_t od kąta; wygaszona izotopia w kołnierzu. |
| `prz:td4-gluck-unknot` | Identyfikacja S4 jako brzegu po wygładzeniu i jawne g; F^{-1} na dopełnieniu zgodne ze sklejeniem, bez uogólniania na nietrywialne sfery. |

## Kontrola delty
- 26/26 etykiet w zachowanej kolejności, 33/33 lokalne ref, 11/11 kwalifikowanych wystąpień (10 różnych celów, TD4-17 tymczasowy); środowiska i 280/280 nawiasów klamrowych zbilansowane. 23/23 przypięte bloby niezmienione.
- Cztery współczynniki formy B_+ sprawdzono przez rozwinięcie kwadratów; regresja 68750 zestawów m=1..10, n=2..12, a,b od −12 do 12 potwierdza równość i brak wartości −1 (test pomocniczy, nie zastępuje dowodu ogólnego).
- Bez aktywacji, formalnych E3/DG-01/R3/S3, technicznego CI/PDF i resolvera. Audyt naprawczy zakończony. Następnie jeden wspólny E3/DG-01, jeden S3/R3 i odbiór techniczny.
