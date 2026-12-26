# AM2-13–16 — pojedyncza lokalna rewalidacja DK-01 (12.12.2026)

Właściciel AM2-DK01-R3S3-2026-12-11. Podstawa: [diagnostyka](2026-12-11-AM2-13-16-R3-S3-diagnostic.md), [naprawy](2026-12-12-AM2-13-16-R3-S3-repair.md), [historyczny odbiór merytoryczny](AM2-13-16-uzgodnienie-jednostek-i-zaleznosci-2026-12-04.md) (34 dowody i 23 przykłady). Jeden odczyt zmienionych jednostek, z punktową korektą pozostałości i sprawdzeniem ich końcowego zapisu; bez powtarzania E3/DG-01/2+1. Historyczne E0 i in_progress zachowane.

## AM2-13

Blob diagnostyczny cd3fe237f86b4ee295d26e5e544212328cece406, końcowy e7a3ce5bf99aa05916e387b0bdbd2681b56dca36, commit 233b2d4b2f82440ac697f083e2386a7981af472f. Wiersze poniżej odnoszą się do zakresów oryginalnej diagnostyki.

| Zakres | R3 | S3 | Wynik lokalnego odczytu |
|---|---|---|---|
| 11–26 | PASS | PASS | Obie normy na R^n i R^m, odpowiednie indeksy; oszacowania bez zmian. |
| 27–39 | PASS | PASS | Punkt skupienia w R^n, dodatnie progi i norma wartości. |
| 40–68 | PASS | PASS | Ciągi w przebitej dziedzinie; minimum skończone, epsilon/sqrt(m). |
| 69–83 | PASS | PASS | Zupełność R^m dla Cauchy'ego; skalarny rachunek rozdzielony. |
| 84–95 | PASS | PASS | Obie krzywe do p, złożenie do R^m; argument unika p. |
| 96–116 | PASS | PASS | Parametry rzeczywiste; prosta i parabola, rachunek zachowany. |
| 117–201 | PASS | PASS | Dziedzina wykresu i parametr t∈[-2,2]; bez wykonania kodu. |
| 202–212 | PASS | PASS | Obie kolejności granic zapisane, każda współrzędna ustalona. |
| 213–239 | PASS | PASS | Przedziały I,J, dziedzina g; epsilon/2 i delta/2 zapewniają oszacowanie. |
| 240–251 | PASS | PASS | Ciągi niezerowe indeksowane; brak granicy dla ustalonego x≠0; AM1-19. |
| 252–279 | PASS | PASS | Pełna przebita kula zapewnia punkt skupienia; supremum rozszerzone i normalizacja. |
| 280–288 | PASS | PASS | Przedłużenie do całej R², oszacowanie i ciągłość poza zerem. |
| 289–305 | PASS | PASS | Ciągi w A, równoważność w p ze składowymi; korekta przecinka. |
| 306–327 | PASS | PASS | Przekroje jako złożenia z izometrycznymi zanurzeniami, właściwe dziedziny. |
| 328–335 | PASS | PASS | Otwarte i domknięte przeciwobrazy oraz topologia względna B. |
| 336–352 | PASS | PASS | Dziedzina ilorazu P/Q, rzuty i niezerowy mianownik. |
| 361–387 | PASS | PASS | Ciągi i podciągi, puste K; Bolzano–Weierstrass ma właściwy wymiar. |
| 388–429 | PASS | PASS | Metryka odziedziczona, topologia pokrycia, separacja i wspólny promień. |
| 430–451 | PASS | PASS | W (ii) jawna ciągłość i zwartość, kresy po K; Heine–Cantor. |
| 452–462 | PASS | PASS | P na R², kula domknięta i ciągi punktów. |
| 463–473 | PASS | PASS | Kwadrat normy jako funkcja; właściwa kula i oszacowanie Lipschitza. |
| 474–491 | PASS | PASS | Domknięcie w R^n, wszystkie pary, przedłużenie zachowuje C i α. |

## AM2-14

Blob diagnostyczny ece72ae02b05075fc1b5a0a92e2b0ad49041e941, końcowy 13da0e04fb9a148758690b6e3c945d0b5a865e47, commit 72c293f496facb811d91848e8314cc3fbc684f7c. Wiersze poniżej odnoszą się do zakresów oryginalnej diagnostyki.

| Zakres | R3 | S3 | Wynik lokalnego odczytu |
|---|---|---|---|
| 12–18 | PASS | PASS | Otwarta kula, rzeczywiste t i promień zależny od kierunku. |
| 19–41 | PASS | PASS | Przebity przedział i jednostronny odcinek; dowolna dziedzina z p. |
| 42–51 | PASS | PASS | Przekrój do R^m, zerowy kierunek daje zero wektorowe. |
| 52–79 | PASS | PASS | Współrzędne, podstawienie s=λt z kontrolą dziedziny. |
| 80–109 | PASS | PASS | Lewostronne podstawienie, wspólny promień, λ≥0. |
| 110–119 | PASS | PASS | Rzeczywista funkcja i kierunek, jednostronna pochodna; RTPC zgodny. |
| 120–133 | PASS | PASS | Typy dwóch funkcji i wyników, reguły skalarne. |
| 134–149 | PASS | PASS | Parametryzacja krzywej przekroju, styczny (u,∂_u f). |
| 150–180 | PASS | PASS | Przedział przekroju i punkty w R², iloraz siecznej. |
| 181–208 | PASS | PASS | Styczna w płaszczyźnie parametr–wysokość i zanurzenie w R³. |
| 209–290 | PASS | PASS | Zakres kąta 0–360 co 5 stopni, radiany w kodzie; kod niewykonywany. |
| 291–333 | PASS | PASS | Iloraz na D bez otwartości, niezerowy mianownik wzdłuż prostej. |
| 334–345 | PASS | PASS | Funkcja g i oś jako dziedzina 1/g; pochodna wzdłuż osi. |
| 346–357 | PASS | PASS | Dziedzina exp i parametry, łańcuchowa w jednej zmiennej. |
| 358–373 | PASS | PASS | Przestrzeń operatorów i jednoznaczność z wartości na wszystkich h. |
| 374–400 | PASS | PASS | Macierz m×n i implikacje rozróżnione; jawny A=D_Gf(p). |
| 401–414 | PASS | PASS | Gradient we współrzędnych, iloczyn skalarny; wzór przy liniowym reprezentancie. |
| 415–437 | PASS | PASS | Sfera niepusta, v=0 daje oba ekstrema wszędzie. |
| 438–451 | PASS | PASS | Gâteaux w każdym punkcie, rachunek przyrostu niezmieniony. |
| 452–467 | PASS | PASS | q:R²→R, kierunek (1,1) i niezerowy parametr. |
| 468–483 | PASS | PASS | q_1 i typ Jacobiego, brak addytywności niezmieniony. |
| 484–493 | PASS | PASS | g i zerowy operator, ścieżka x³; zgodny RTPC. |

## AM2-15

Blob diagnostyczny f9998fe334be269035fc0f8191961516a7693aa9, końcowy 50ec063f8b7734a15a1aba5a0fb1a6d9ce8e82ac, commit 9ab62e5e7f752584244758120b28905ec775e5f7. Wiersze poniżej odnoszą się do zakresów oryginalnej diagnostyki.

| Zakres | R3 | S3 | Wynik lokalnego odczytu |
|---|---|---|---|
| 1–17 | PASS | PASS | E unormowana, F Banacha, przestrzeń operatorów z normą. |
| 24–39 | PASS | PASS | Kula reszty określona przed użyciem, epsilon–eta i h=0. |
| 40–55 | PASS | PASS | D² tylko przy różniczkowalności Df, poprawna ewaluacja. |
| 57–72 | PASS | PASS | E zerowa, skalar a, Gâteaux reprezentuje wszystkie kierunki. |
| 73–101 | PASS | PASS | Reszta w F i tv w kuli; ciągłość i jednoznaczność. |
| 102–130 | PASS | PASS | Sfera i supremum rozszerzone, normalizacja niezerowego h. |
| 131–152 | PASS | PASS | Typ operatora zerowego i kierunki; parabola obala Frécheta. |
| 153–221 | PASS | PASS | q poza początkiem i granica wzdłuż paraboli, nie wspólna. |
| 222–261 | PASS | PASS | c00, e_k, v_n, indeks sufitu i zanurzenie w ℓ². |
| 262–282 | PASS | PASS | Typy odwzorowań i złożenia, afiniczne E→F. |
| 283–308 | PASS | PASS | Reszty na właściwych kulach, h≠0 i k=0 osobno. |
| 309–321 | PASS | PASS | Krzywa R→R² i jawna pochodna; kontrprzykład łańcuchowej. |
| 322–356 | PASS | PASS | Dwuliniowa norma i pochodna pary; reszta kwadratowa. |
| 357–367 | PASS | PASS | Iloraz na kuli z g≠0, odwrotność skalarna. |
| 368–379 | PASS | PASS | Iloczyn punktowy, DP(u) i norma supremum. |
| 380–396 | PASS | PASS | Dziedzina V_{p,j} określona przed przekrojem; i_j izometryczne. |
| 397–413 | PASS | PASS | Pochodna zanurzenia i suma blokowa, poprawne złożenie. |
| 414–439 | PASS | PASS | Funkcjonał normujący, M≥0, w=0 osobno. |
| 440–452 | PASS | PASS | Wspólne otwarte V, wszystkie bloki z normą maksimum. |
| 453–507 | PASS | PASS | Punkty p_j i krzywe, reszta z E_j do F; wspólny promień i teleskopowanie. |
| 509–573 | PASS | PASS | Przekroje na uporządkowanych odcinkach, parametry dla zerowych przyrostów; A i r. |
| 574–585 | PASS | PASS | C¹ na otwartym U, Df ciągłe w normie operatorowej. |
| 586–604 | PASS | PASS | D_jf na U, różnica operatorów i skończona suma. |
| 605–636 | PASS | PASS | Normy równoważne i ilorazy, E=0 osobno. |
| 637–661 | PASS | PASS | Funkcje składowe i operator z R do R^m; zmiana norm dopuszczalna. |
| 662–683 | PASS | PASS | Złożenie operatorów i ciągłość w p. |
| 684–689 | PASS | PASS | Przykład rzeczywisty z RTPC zachowuje nieciągłą pochodną. |
| 690–704 | PASS | PASS | R3: f:U→R na rzeczywistym Hilbercie; Riesz jednoznacznie reprezentuje Df(p); dx_j funkcjonały. |
| 705–719 | PASS | PASS | Typy f,g i rozmiary macierzy, reguła łańcuchowa. |
| 720–769 | PASS | PASS | Krzywe do R^n, ewaluacja na 1, oba rachunki; usunięto podwójny przecinek. |
| 770–784 | PASS | PASS | Operator mnożenia i pochodne blokowe w X. |
| 785–801 | PASS | PASS | Kowektor tylko dla F=R, Riesz tylko przy strukturze Hilberta. |
| 802–819 | PASS | PASS | Tensor algebraiczny nad R, baza sprzężona, d=0. |
| 820–842 | PASS | PASS | Typy baz i f:U→F, macierz po wyborze baz; skończony rząd. |
| 843–857 | PASS | PASS | Afiniczny wykres, reszta tylko gdy p+h∈U. |
| 858–871 | PASS | PASS | Płaszczyzna i różniczka R²→R, błąd kwadratowy. |
| 872–949 | PASS | PASS | Dwa suwaki −1 do 1 co 0,1; formuły, kod niewykonywany. |

## AM2-16

Blob diagnostyczny b5ade7fce56d8f556bc123f6c60e361786740134, końcowy 8616b2a5f08b3069255c4002af7d06c8ef7041bf, commit 442d86a70dc4e7a1fa27c5705dbf0bd64e7c899a. Wiersze poniżej odnoszą się do zakresów oryginalnej diagnostyki.

| Zakres | R3 | S3 | Wynik lokalnego odczytu |
|---|---|---|---|
| 1–11 | PASS | PASS | Rzeczywiste normy i odcinek, parametr w [0,1]. |
| 12–35 | PASS | PASS | Przekrój i afiniczna mapa na przeciwobrazie U, Lagrange/Rolle AM1-22. |
| 36–41 | PASS | PASS | Kontrprzykład skalarny o niezerowym operatorze. |
| 42–72 | PASS | PASS | Cauchy: oba mianowniki niezerowe przed dzieleniem. |
| 73–96 | PASS | PASS | Oszacowanie w normie operatorowej; x=y osobno. |
| 97–132 | PASS | PASS | Krzywa, prędkość, punkty i wektor w R²; kod bez zmian. |
| 133–170 | PASS | PASS | Rzut na w, zachowane hipotezy; w=0 osobno. |
| 171–187 | PASS | PASS | C¹ na odcinku z jednostronnymi pochodnymi, F Banacha. |
| 188–209 | PASS | PASS | Moduł ciągłości i oznaczony podział; suma w F. |
| 210–235 | PASS | PASS | Przekrój C¹ i całka Riemanna; norma sum i przejście do granicy. |
| 236–258 | PASS | PASS | R3: rzeczywista algebra Banacha lub ograniczenie skalarów; DP nad R, ciągłość operatorowa. |
| 259–280 | PASS | PASS | Wypukłe V, M, lokalna kula i stała Lipschitza. |
| 281–299 | PASS | PASS | Otoczenie w U i supremum po kuli jednostkowej. |
| 300–310 | PASS | PASS | Rzeczywista funkcja na rozłącznym U; n≥2. |
| 311–355 | PASS | PASS | Otwarty spójny V, funkcja i pochodna w odpowiednich typach; punkty w V. |
| 356–374 | PASS | PASS | Operator zerowy, poziomica i pusty U. |
| 375–391 | PASS | PASS | g:U→F, norma operatorowa, wypukłe V. |
| 392–413 | PASS | PASS | m>q≥0 i odwrotność z metrykami odziedziczonymi. |
| 414–426 | PASS | PASS | Izomorfizm ograniczony, niezerowe E,F; m i q dodatnie. |
| 427–446 | PASS | PASS | Macierz, operator I, norma euklidesowa, kula 1/4. |
| 447–474 | PASS | PASS | Reszta i normy, całka wektorowa; skalarny przykład ostrości. |
| 475–540 | PASS | PASS | Norma operatorowa funkcjonału równa normie reprezentanta; kod bez wykonania. |
| 541–568 | PASS | PASS | Krzywa i jednostronne pochodne, jednostajny próg i całka. |
| 569–606 | PASS | PASS | Otwarte V, A, s z t+s∈[0,1], lemat bez zupełności. |
| 607–616 | PASS | PASS | Supremum po domkniętej kuli, granica w E. |
| 617–638 | PASS | PASS | a_n>0, φ_n:R→R, f:E→E; ograniczenie pochodnej. |
| 639–658 | PASS | PASS | Ilorazy w ℓ² i kontrola ogona n>N, skończona suma. |
| 659–686 | PASS | PASS | Ciągłość w ustalonym kierunku, e_n i norma operatorowa; nie Fréchet. |

## Kontrola zależności i ograniczenia

42/42 kwalifikowane wystąpienia atlasref znaleziono w źródłach ich właścicieli (AM1-07,14,15,16,19,22, TOP-12, RTPC-17,19); 71/71 ref/eqref ma etykiety w AM2-01–03 i 13–17. Sprawdzono zgodność hipotez AM1 dla zwartości, przedłużenia i Heinego–Cantora, RTPC dla gradientu, reguł i kontrprzykładów. Reguły w AM2 rozszerzają rachunek na przestrzenie unormowane własnym argumentem bez zupełności. Nie jest to wynik produkcyjnego resolvera. Zachowano etykiety, środowiska oraz listingi i TikZ. Lokalny odczyt R3/S3 109/109; CI/PDF nowych wejść otwarte, bez nowego E3/DG-01 i bez pełnego globalnego odbioru. Łącznie 345/1377 lokalnie potwierdzonych. Odbiór CI/PDF 12/40 na wcześniejszych wejściach. Następnie osobne żądanie CI AM2-13–16 i naprawy AM2-17–20.
