# AZ1-27 — pierwsza stabilizacja, partia 2/3

11.12.2026. Wejście ebd341783a767655283559e76ed4c01ab2b856b2, blob 36f80c73dc9607692892084528bd825f78ac022e. Czysty odczyt zmienionych jednostek sekcji 1–2 (w. 133–203, 270–337), niezależny odczyt sekcji 4 (w. 587–935). Porównanie z 24b1c2c1e257cc39b7e51ab4538db32fb41fb944: sekcje 3–6 identyczne bajtowo, sekcji 3 nie odczytywano powtórnie. Standardy i plan na wejściu zgodne z poprzednią partią. Źródła nie zmieniono.

## Punktowa rewalidacja partii 1
- R3/S3 PASS: A niepuste po rozpatrzeniu pustej rodziny; w metryce ograniczonej do A każdy ciąg ma podciąg z granicą w A. Brak skończonego pokrycia kulami daje ciąg o odległościach co najmniej eta, bez podciągu Cauchy'ego; argument z kontrciągiem kul 1/n daje wspólny promień podporządkowany dowolnemu otwartemu pokryciu; skończona sieć z tym promieniem daje skończone podpokrycie. Nie potrzeba zupełności otaczającej przestrzeni.
- R3/S3 PASS: GT-12::lem:topog-jednostajne-zwarta-ciagowa stosuje się do zwartego A i do zwartego domknięcia rodziny ograniczeń w normie supremum; w Montelu parametr f jest jawnie ustalony, odcinek pozostaje w U, rachunek całki bez zmian. Partia 1 czysta po rewalidacji; nie zaliczano drugiej rundy.

## Sekcja 4
| Jednostka | R3 | S3/DG-01 |
|---|---|---|
| 590–622 kontekst | PASS | PASS: sfera, metryka, typy, H(U)=M(U) plus stała nieskończoność, topologia |
| 624–656 definicja | PASS | PASS: bez ciągłości w definicji granicy, topologia tylko dla ciągłych, pusty K, jawny podciąg |
| 658–692 granica i ciągłość | PASS | PASS: epsilon/3 na kole domkniętym, wnętrze daje otoczenie |
| 694–743 wybór mapy i porównanie metryk | PASS | PASS: T identyczność lub izometria I, c>0, wspólne R=2/c, jawna nierówność |
| 744–773 holomorficzność | PASS | PASS: obrazy w V_0 lub V_infty, mapa dziedziny identyczność, Weierstrass na kole otwartym, alternatywa z definicji AZ1-15 |
| 775–821 kryterium i względna zwartość | PASS | PASS: metryka D_s, wyczerpanie, argument z sekcji 1 stosuje się do dowolnej przestrzeni metrycznej |
| 823–846 normalność ⇒ równociągłość | PASS | PASS: poprawna negacja, jeden zwarty zbiór, trzy składniki dążą do zera |
| 848–864 równociągłość na zwartych | PASS | PASS: skończone podpokrycie, wspólna delta |
| 866–904 Ascoli | PASS | PASS: S: sfera Riemanna → S², czynnik 2, ciągłość i względna zwartość punktowa, domknięta sfera, powrót S^{-1} |
| 906–935 przekątna | PASS | PASS: indeksy, pusty K_m, zgodność ograniczeń, każdy zwarty K w pewnym K_m, holomorficzna granica |

W sekcji 4 oba dowody bez zmian i bez nowych defektów. Zgodność map zweryfikowano w AZ1-15 w. 39–130; typ meromorficzności w. 155–166, wzory i normalizacja w AZ1-01, metryzacja GT-18, wyczerpanie GT-14, twierdzenie Ascoliego AM2-19. AM2-19 również przywołuje ogólną równoważność zwartości i zwartości ciągowej bez dowodu w tym miejscu; odnotować jako zależność do globalnego uzgodnienia z GT. Nie modyfikowano AM2 ani GT. Nie ma potrzeby kopiowania dowodu Ascoliego w AZ1-27.

## Kontrola statyczna
15 wystąpień kwalifikowanych, 14 różnych celów sekcji 4, 6 rozdziałów właścicielskich, wszystkie etykiety odnalezione:
- chapters/pl/complex_analysis_i/01-geometria-plaszczyzny-zespolonej.tex — 99a844b81bb8d224104e155350ca3988dcb67e85 — AZ1-01::az1:def:chordal, AZ1-01::az1:thm:chordal-formula, AZ1-01::az1:thm:inversion-isometry, AZ1-01::az1:cor:chordal-comparison
- chapters/pl/complex_analysis_i/15-funkcje-meromorficzne.tex — 3069de24d94968db4b7f016c192c1badbea7f516 — AZ1-15::az1:def:sphere-holomorphic-map, AZ1-15::az1:def:meromorphic-function, AZ1-15::az1:def:riemann-sphere-charts, AZ1-15::az1:prop:riemann-sphere-transitions
- chapters/pl/general_topology/18-przestrzenie-odwzorowan-i-topologia-zwarto-otwarta.tex — 763d3fc7d3cd54aebbed88657e7de20f9310ee48 — GT-18::def:topog-odwzorowania-Ck, GT-18::thm:topog-odwzorowania-zwarto-otwarta-jednostajna, GT-18::thm:topog-odwzorowania-metryka-wyczerpanie
- chapters/pl/complex_analysis_i/11-granice-funkcji-holomorficznych.tex — d65646d3192f9a5a5396e7f7d8767c84af357ffe — AZ1-11::az1:thm:weierstrass-holomorphic-limit
- chapters/pl/general_topology/14-zwartosc-lokalna.tex — fc84b40531bbf07ba5348f90323e168edf2abae1 — GT-14::thm:topog-lokalna-wyczerpanie
- chapters/pl/mathematical_analysis_ii/19-przestrzenie-funkcji-rozniczkowalnych.tex — bce44feeb5fff3640a7fc6fd72257a80d284d540 — AM2-19::ma2:thm:ascoli-compact
Całość 1615 wierszy, 25 etykiet, 27 odsyłaczy lokalnych (wszystkie rozpoznane), 46 kwalifikowanych wystąpień (28 celów), zgodne środowiska. Zaliczone części pierwszej stabilizacji 2/3, 8/14 dowodów, pokrycie 935/1615 wierszy. Pełne rundy 0/2. Bez zmian źródła, przykładów, aktywacji, wykonawczego resolvera, CI/PDF, pełnego skanu archiwów, aktualnego ITER6 i formalnych awansów.

Następnie pierwsza stabilizacja sekcji 5–6, sześć dowodów.