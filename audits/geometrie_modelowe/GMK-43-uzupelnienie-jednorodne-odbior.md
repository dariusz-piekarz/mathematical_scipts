# GMK-43 — uzupełnienie ogólnej geometrii jednorodnej, odbiór lokalny (22.12.2026)
Baza gałęzi draft/geometrie-modelowe: 7376292a72f15fed620b8245f938664867eb541f.

## Zakres
Rozbudowa drukowanego rozdziału 54 bez powtarzania dotychczasowych części ani pełnych dowodów GLR: ogólna postać G/H, efektywność i jądro, izotropia Ad na ilorazie g/h, bijekcja między tensorami niezmienniczymi i danymi H-niezmienniczymi, kryterium metryki przez zwartość domknięcia obrazu izotropii, uśrednianie, jednoznaczność z dokładnością do skalowania, struktura konforemna bez metryki, dopełnienie reduktywne, komutatory modeli klasycznych, CP^m z metryką Fubiniego–Study'ego i sprawdzeniem struktury kählerowskiej. Schemat transportu tensorów; dodano CP^m do tabeli modeli.
Zgodnie z decyzją autora materiał dawnego GMK-54–55 w zakresie właściwym dla Kleina przeniesiono do GMK-43; zakres ogólnych geometrii ilorazowych pozostawiono jako plan osobnego skryptu, a geometria orbifoldowa pozostaje oddzielnym skryptem. Dalej GMK-49 (przestrzenie symetryczne i synteza Cayleya–Kleina), po nim atlas. Docelowo 60 numerowanych rozdziałów i atlas.

## Odbiór
- Dwa niezależne audyty delty: matematyka; hipotezy, precyzja, semantyka, odsyłacze i ilustracja. PASS po doprecyzowaniu dyfeomorfizmu dla przechodniej orbity (twierdzenie Sarda), domkniętości H/N i submersji, działania na tensorach, zwartości grupy domkniętej oraz map CP^m. Uzupełnienia sprawdzono w delcie.
- Ponowne wykorzystanie źródeł: GLR-05 — glr:thm:gladki-iloraz, glr:thm:orbita-jednorodna; GLR-11 — glr:thm:izotropia-styczna, glr:thm:metryka-niezmiennicza-izotropia, glr:prop:dopelnienie-reduktywne; GRTOP-07 — thm:haar-main-23 i sekcje normalizacji/prawej miary; DG-15 — twierdzenie Sarda. Odsyłacze konkretnymi rozdziałami w PDF, bez powielania ich dowodów.
- 6000 konfiguracji numerycznych: uśrednianie metryki, niezależność reprezentanta, komutatory i izotropia zespolona — PASS.
- Reader: 59 dokumentów, 2769 obiektów, 997 etykiet, 959/959 odsyłaczy, 0 błędów, duplikatów i ostrzeżeń.
- Odbiór lokalny, bez produkcyjnego CI i bez integracji do ITER6.

## SHA256 źródeł
479306f4b0d71a3266d30de69aa32cd11b408304d7dbe39da3020b0fbc7a4157  43-geometrie-modelowe-jednorodne.tex
f614e8d0848de3c8d6d2d477f359952a30192e0912e4540d4539d3ea8938e8e0  plan_geometrii_plaszczyzn_i_kleina.md

## PDF
569 stron; rozdział 54 (GMK-43) s. 511–522; uzupełnienie od sekcji 54.8, s. 517–522; nowy schemat s. 519. 1410 linków, 0 błędnych, brak widocznych komend TeX i dawnej terminologii. Ostatni przebieg pdflatex bez przepełnień, niezdefiniowanych odsyłaczy i żądań ponownego składu. Uzupełnione strony i schemat obejrzano po korekcie etykiety.
Następnie: GMK-49 — przestrzenie symetryczne i synteza Cayleya–Kleina.
