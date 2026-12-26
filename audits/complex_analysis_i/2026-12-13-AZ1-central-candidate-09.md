# AZ I — centralna formalizacja, partia 9: AZ1-04–08

13.12.2026. Head b0b99a64c40cd41cc90dc8f4ac26c44bd5c030c4, raportowana baza PR 2a8a9ad6b7217631b3b170b13121428ba4c35fc2. Pięć przebiegów na head success: AZ I 49098318086, terminologia 49098318087, RTPC/FSG 49098318060, gradacja 49098318056, zwartość 49098318118. Zachowano dowód wizualny PDF 364 stron z artefaktu 16645256999 na niezmienionych wejściach kompilacji AZ I. Nie ponawiano CI ani oględzin. ITER6 w porównaniu przesunięty o 12 commitów, 16 ścieżek (Lean, dokumentacja, testy aplikacji, RTPC), bez zmian źródeł AZ I i użytych tutaj rozdziałów. Ostateczne uzgodnienie bazy przed merge otwarte; API PR zwracało zmienne mergeable i draft. Nie scalano.

| Rozdział | Aktualny blob | Dowody | Grupy | Jednostki formalne | Przykłady | Zależności (z zestawu walidacji) |
|---|---|---:|---:|---:|---:|---:|
| AZ1-04 | 059e3ade09bfe6f1c89a98e166491d271a61fd65 | 20/20 | 37/37 | 29 | 0/0 | 4/4 |
| AZ1-05 | 6222a5802e34522ed653c221130382be4ec78243 | 11/11 | 19/19 | 16 | 1/1 | 7/7 |
| AZ1-06 | eab47f367439aabfbadbf3b7351e2b7886b2ed31 | 9/9 | 19/19 | 9 | 0/0 | 7/7 |
| AZ1-07 | 0d5943891f4f73a96bde6b81d0f84c0c32684ed4 | 21/21 | 50/50 | 26 | 0/0 | 12/12 |
| AZ1-08 | 364977f823fb630b0b4527625b960e003c1d8ba8 | 10/10 | 17/17 | 10 | 0/0 | 8/8 |

## AZ1-04

Dwie pełne rundy w trzech partiach każda, 37/37 grup, 20/20 dowodów, 5/5 sekcji, 1641/1641 wierszy. Sceptyczny odczyt na identycznym źródle. AA-25: jawne klasy [A],[v], typy, ta sama reguła działania i argument wierności przez trzy proste; aktualny blob różny od migawki inwentaryzacji. Pozostałe trzy zależności identyczne. Brak wyodrębnionych przykładów, kontrprzykładów i odrębnych rachunków w pełnym odczycie 37 grup. Testy brzegowe są częścią dowodów.

Przypięte zależności (historyczny → aktualny blob):
- chapters/pl/complex_analysis_i/01-geometria-plaszczyzny-zespolonej.tex: 99a844b81bb8d224104e155350ca3988dcb67e85 → 99a844b81bb8d224104e155350ca3988dcb67e85
- chapters/pl/complex_analysis_i/02-rozniczkowalnosc-zespolona.tex: 8d1392addfd1cf0d1d09bc99e1d18166f2df25e0 → 8d1392addfd1cf0d1d09bc99e1d18166f2df25e0
- chapters/pl/complex_analysis_i/03-zespolone-funkcje-elementarne.tex: 6a7235de1819226b60878f91af8cbda40b2aefe2 → 6a7235de1819226b60878f91af8cbda40b2aefe2
- chapters/pl/abstract_algebra/25-skonczone-podgrupy-pgl2.tex: ebe32d859d5edbd97fec65bb2d9ab9623740fba6 → 7e79d68c7760a2326e9304d78adfacbb988de594

## AZ1-05

19/19 grup teorii i 1/1 przykład; grupa 2 doprecyzowana w sceptycznym odczycie, następnie docelowo zamknięta targeted-closure-01. 22 lokalne doprecyzowania typów, niezmienione hipotezy i rachunki. az1:ex:integral-log-segment, 1+1 w stabilization-01 i skeptical-01; przykład na odcinku od 1 do i, zachowany rachunek.

Przypięte zależności (historyczny → aktualny blob):
- chapters/pl/complex_analysis_i/01-geometria-plaszczyzny-zespolonej.tex: a896caa7abb4b44ff4c91e52df44242587f041d0 → 99a844b81bb8d224104e155350ca3988dcb67e85
- chapters/pl/complex_analysis_i/02-rozniczkowalnosc-zespolona.tex: 2a1e7ab32ac47d7ae64154c3df928e2839df4717 → 8d1392addfd1cf0d1d09bc99e1d18166f2df25e0
- chapters/pl/complex_analysis_i/03-zespolone-funkcje-elementarne.tex: b4e469f4bbaeb09a24b91fcee83df12f023b26fc → 6a7235de1819226b60878f91af8cbda40b2aefe2
- chapters/pl/mathematical_analysis_i/30-calka-riemanna.tex: 7e8832a7597bcdcaaddbc15163292db7c4708b11 → 18657333469cfc952e6b459c653db0bad836dc40
- chapters/pl/mathematical_analysis_ii/29-calka-lebesguea-w-rn.tex: 35a935eaccc2ea3a39bd3d79272dbccfbaff94ea → b638547519cd89821bfec132fe7d6c8ef5a7a16a
- chapters/pl/mathematical_analysis_ii/35-krzywe-dlugosc-i-prostowalnosc.tex: 6527a120bc310f1de59ffc9b1cbe6e8d6a7e368e → b8c84a3e028fb7c30ce85930f621a234f9e65851
- chapters/pl/mathematical_analysis_ii/39-calki-skierowane-i-zorientowane.tex: d9b5c42a15b74b0d6709deb4d7b4c848a501c39f → 01d2c5c8e7e4066108b1a97d698298e63a45cc65

## AZ1-06

19/19 grup, 9 dowodów. Druga stabilizacja 17 czystych grup i dwa doprecyzowania 9/11 rozliczone w targeted-stabilization-02; sceptyczny pełny odbiór. 22 lokalne doprecyzowania typów, zachowane znaki, oszacowania i argument punktu wyjątkowego. Brak nowych przykładów; końcowe przypomnienie 1/z i brak pierwotnej wykorzystuje rachunek AZ1-05, bez ponawiania.

Przypięte zależności (historyczny → aktualny blob):
- chapters/pl/complex_analysis_i/01-geometria-plaszczyzny-zespolonej.tex: a896caa7abb4b44ff4c91e52df44242587f041d0 → 99a844b81bb8d224104e155350ca3988dcb67e85
- chapters/pl/complex_analysis_i/02-rozniczkowalnosc-zespolona.tex: 2a1e7ab32ac47d7ae64154c3df928e2839df4717 → 8d1392addfd1cf0d1d09bc99e1d18166f2df25e0
- chapters/pl/complex_analysis_i/05-calkowanie-zespolone.tex: 33a89d47427f9b8eb25141b7b898d630dbdea65a → 6222a5802e34522ed653c221130382be4ec78243
- chapters/pl/mathematical_analysis_i/30-calka-riemanna.tex: 7e8832a7597bcdcaaddbc15163292db7c4708b11 → 18657333469cfc952e6b459c653db0bad836dc40
- chapters/pl/mathematical_analysis_ii/35-krzywe-dlugosc-i-prostowalnosc.tex: 6527a120bc310f1de59ffc9b1cbe6e8d6a7e368e → b8c84a3e028fb7c30ce85930f621a234f9e65851
- chapters/pl/mathematical_analysis_ii/39-calki-skierowane-i-zorientowane.tex: d9b5c42a15b74b0d6709deb4d7b4c848a501c39f → 01d2c5c8e7e4066108b1a97d698298e63a45cc65
- chapters/pl/mathematical_analysis_ii/40-twierdzenie-stokesa-i-twierdzenia-calkowe.tex: 589009f1b761c8139e03620ac0b8c0dd5dd98b28 → 273a00c2d55f5e4bb2add3e9728d9d5504e62d1b

## AZ1-07

50/50 grup teorii. Pierwszy odczyt po naprawie ośmiu grup i 11 styków; drugi pełny odczyt, sceptyczny pełny odbiór. Korekty techniczne mathscr→mathcal, AT-04→TOP-04, następnie jawne konteksty otwartych zbiorów i 36 lokalnych typów; wszystkie zachowane dowody. AZ1-09 dodatkowy plik zestawu testowego, bez bezpośredniego atlasref, zgodność kontekstów udokumentowana w S3-context-types-04. Pełny sceptyczny odbiór nie wykazał odrębnych przykładów. Lemat o kwadracie jest częścią dowodu separacji; dwa wystąpienia na przykład oznaczają wybór podziału i drogi w dowodach.

Przypięte zależności (historyczny → aktualny blob):
- chapters/pl/complex_analysis_i/01-geometria-plaszczyzny-zespolonej.tex: a896caa7abb4b44ff4c91e52df44242587f041d0 → 99a844b81bb8d224104e155350ca3988dcb67e85
- chapters/pl/complex_analysis_i/02-rozniczkowalnosc-zespolona.tex: 2a1e7ab32ac47d7ae64154c3df928e2839df4717 → 8d1392addfd1cf0d1d09bc99e1d18166f2df25e0
- chapters/pl/complex_analysis_i/03-zespolone-funkcje-elementarne.tex: 9e0273918d6c218e0bdf3e3dd0b4a5f321543bf5 → 6a7235de1819226b60878f91af8cbda40b2aefe2
- chapters/pl/complex_analysis_i/05-calkowanie-zespolone.tex: 33a89d47427f9b8eb25141b7b898d630dbdea65a → 6222a5802e34522ed653c221130382be4ec78243
- chapters/pl/complex_analysis_i/06-lokalne-twierdzenie-cauchyego.tex: 68c16ad379255f512c872928efc2983a196a2b26 → eab47f367439aabfbadbf3b7351e2b7886b2ed31
- chapters/pl/complex_analysis_i/08-wzor-calkowy-cauchyego.tex: ef92fab91e4c586a2c6f4d2b47a7015d13536905 → 364977f823fb630b0b4527625b960e003c1d8ba8
- chapters/pl/complex_analysis_i/09-analitycznosc.tex: f19902d8567bb532817c8e7b965e4466107565d5 → a4d65eb2a4b36b2d7c34be313b291b8da818c559
- chapters/pl/complex_analysis_i/10-podstawowe-twierdzenia.tex: 59178ec593ffaa75288aaa78402276d215a3bef4 → fc45bb597160c6dbfff3f1b79ed2557c43bc3c7c
- chapters/pl/complex_analysis_i/11-granice-funkcji-holomorficznych.tex: 85a8aaca49d7abd4f19894a71e52cb9022438b06 → d65646d3192f9a5a5396e7f7d8767c84af357ffe
- chapters/pl/mathematical_analysis_ii/38-formy-rozniczkowe-i-calkowanie-form.tex: 9294eb78afe97338994874919da06fb23887e21f → 4bd914b69646540025f615a7a507445972eec063
- chapters/pl/mathematical_analysis_ii/40-twierdzenie-stokesa-i-twierdzenia-calkowe.tex: 589009f1b761c8139e03620ac0b8c0dd5dd98b28 → 273a00c2d55f5e4bb2add3e9728d9d5504e62d1b
- chapters/pl/algebraic_topology/04-homotopia-nakrycia-i-komorkowe-modele-przestrzeni.tex: c121a2d27a0a95276f4cfdc0dbe512fd38261c2f → 2f9c415001ae94d1a5b61d542f3aa7733f178f40

## AZ1-08

17/17 grup teorii po pełnych 2+1; 20 lokalnych zastąpień typów, zachowane warunki holomorficzności, jednostajna zbieżność ilorazów i oszacowania Cauchy'ego. Brak nowych przykładów; historyczny kontrprzykład 1/z pochodzi z AZ1-05 i nie wymaga powtarzania rachunku.

Przypięte zależności (historyczny → aktualny blob):
- chapters/pl/complex_analysis_i/01-geometria-plaszczyzny-zespolonej.tex: a896caa7abb4b44ff4c91e52df44242587f041d0 → 99a844b81bb8d224104e155350ca3988dcb67e85
- chapters/pl/complex_analysis_i/02-rozniczkowalnosc-zespolona.tex: 2a1e7ab32ac47d7ae64154c3df928e2839df4717 → 8d1392addfd1cf0d1d09bc99e1d18166f2df25e0
- chapters/pl/complex_analysis_i/03-zespolone-funkcje-elementarne.tex: 9e0273918d6c218e0bdf3e3dd0b4a5f321543bf5 → 6a7235de1819226b60878f91af8cbda40b2aefe2
- chapters/pl/complex_analysis_i/05-calkowanie-zespolone.tex: 33a89d47427f9b8eb25141b7b898d630dbdea65a → 6222a5802e34522ed653c221130382be4ec78243
- chapters/pl/complex_analysis_i/06-lokalne-twierdzenie-cauchyego.tex: 68c16ad379255f512c872928efc2983a196a2b26 → eab47f367439aabfbadbf3b7351e2b7886b2ed31
- chapters/pl/mathematical_analysis_i/30-calka-riemanna.tex: 7e8832a7597bcdcaaddbc15163292db7c4708b11 → 18657333469cfc952e6b459c653db0bad836dc40
- chapters/pl/mathematical_analysis_ii/17-pochodne-wyzszych-rzedow.tex: 5507706c575403165fc160a952ad7afb9d95403a → 3340f8e0ef9d7b7dc83ae4425fbc0eafa6fb34e0
- chapters/pl/mathematical_analysis_ii/35-krzywe-dlugosc-i-prostowalnosc.tex: 6527a120bc310f1de59ffc9b1cbe6e8d6a7e368e → b8c84a3e028fb7c30ce85930f621a234f9e65851

## Zmienione kontrakty

- AA-25: porównano definicję aa:def:pgl2-projective i następujący po niej argument wierności, rzeczywisty blob 7e79d68c7760a2326e9304d78adfacbb988de594; starszy wpis inwentaryzacji ebe32d859d5edbd97fec65bb2d9ab9623740fba6 nie jest dowodem aktualnego źródła. Działanie przez klasy macierzy, biegun i obraz nieskończoności oraz wierność zachowane.
- AM1-30: riemann-finite-changes, riemann-algebra, riemann-finite-discontinuities, newton-leibniz, riemann-additivity: jawne typy i skończone zbiory wyjątkowe, dotychczasowe równości i hipotezy. AM2-29: lebesgue-jordan-agreement, jawny typ n i względna ciągłość; przedziały domknięte spełniają hipotezy. AM2-35: curve-c1-length i curve-length-basic, jawne składowe i zakres długości, bez zmiany wzoru dla C¹, addytywności i dopuszczenia zerowej prędkości.
- AM2-39: line-second-speed, line-second, line-orientation, line-additivity, line-polygonal-test, line-star-shaped; jawne pola na śladzie, reprezentant pochodnej, monotoniczna surjekcja, ograniczenia i warunki klasy C¹. W AZ1-05 drogi kawałkami C¹ są absolutnie ciągłe, pola na śladzie ciągłe; zmiany skończone i zgodność całek Riemanna/Lebesgue'a rozliczone, kryterium łamanych pozostaje na niepustym otwartym spójnym U. AZ1-06 wykorzystuje pojęcie gwiaździstości, nie wymaga warunku C² pierwotnej dla własnej konstrukcji.
- AM2-40: green-circulation, jawny otwarty zbiór i cofnięcie formy na zorientowany brzeg; zachowany znak Q_x-P_y oraz hipotezy C¹ w AZ1-06/07. AM2-38: integral-top-form i integral-top-form-chart, jawna bezwzględna całkowalność, pełny rząd i znak lokalnej parametryzacji. W AZ1-07 zwarte zorientowane regularne brzegi, ciągłe formy i jednokrotne parametryzacje, skończone punkty sklejenia miary zero.
- AM2-17: ck-partials, tylko jawne dodatnie całkowite n,m; AZ1-08 używa wszystkich iterowanych ciągłych częściowych. TOP-04: homotopia, pętla, grupa podstawowa i jednospójność, jawne kwantyfikatory, neutralna klasa pętli stałej, niepustość i niezależność od punktu bazowego. AZ1-07 używa obszaru niepustego i homotopii względem końców, kontrakt zachowany.
- AZ1-01/02: porównane definicje obszaru, metryki sferycznej, kryterium zbieżności, lemat łamanej, definicja pochodnej, reguły rachunku i krzywej, CR, kryterium Wirtingera, rozkład i algebra O(U): tezy identyczne poza jawnym przypisaniem współczynnika a w charakterystyce różniczki. AZ1-03: wykładnicza, gałąź logarytmu i pochodna Log, logarytm główny — tezy identyczne. AZ1-05: standardowe drogi, brzeg trójkąta, całka składowa, droga, pierwotna i 1/z doprecyzowane typowo, pozostałe wymienione tezy identyczne. AZ1-06: Cauchy na gwiaździstym — jawny typ F, pozostałe wykorzystane tezy identyczne. AZ1-08/10/11: lokalny wzór, jądro, wyższe pochodne, regularność, Liouville i całka z parametrem — tezy identyczne. AZ1-09 dodatkowa zależność zestawu testowego AZ1-07, bez bezpośredniego atlasref; S3-context-types-04 zachowuje oszacowania i lokalne wyniki.

Formalizacja na podstawie istniejących raportów, bez zmian TeX, bez nowych przykładów i ponawiania matematyki. M/E pozostają linked w kanonicznym rejestrze. Stan po zapisie: DG-01 17/28; DK-01 i E3 po 18/28. AZ1-03: otwarty wyłącznie dowód historycznego sceptycznego odbioru 11 dowodów (partia 8). Następnie AZ1-09–18, archiwa/importerzy, polityka manifestu i wykonawcze sprawdzenie, uzgodnienie bazy, wymagane bramki i scalenie.
