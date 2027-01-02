# RTPC-27 — sceptyczny odbiór sekcji 1, partia 1 (14.12.2026)

Przydział RTPC-DK01-27-2026-12-14; podstawa ITER6 b8945d7495d538798a371aae6d13f9356a8e03d4, raport zakresu 456a2416bb14882b3ceaf31b67552544abd76bdf, poprzedni punkt 12e1303002eb9d4a79d5afedc6c963a1fb5d609b. Raport naprawczy b72c743bb1c60e8597a1e71f04a920db2bedcf2e, pierwszy odczyt 5a78714ae93ab39f683cda4a5a30ac17329765d9, drugi odczyt teorii 8c1d1a07ba59794c05f9a197f79cb37471adc7dc. AGENTS 763afaeca98643e8f8aed77158cfb218cd010b2c oraz standardy DG-01, E3, DK-01, CI, terminologii i plan globalny ponownie pobrano; ich bloby bez zmian. Źródło 9e3e3c4ddb940d4f6d9f3fd16984dd8030a05e77, wiersze 1–194 identyczne znakowo z wersją a15ea02dffd6ecbd255d087cba68915fa092c358 (blob 848c0f1d67394550d70a8de917c21c8ff1010b3e) i wersją po naprawie c844db8b040de6a5e64020f31dd7ed0bcf705390 (blob 05ace34316a33bf5efbd388cba5a8ae69d45fb5a). Odrębny sceptyczny odbiór wykorzystujący dwa czyste odczyty teorii i jeden odczyt przykładu; bez ponawiania historycznego rachunku.

| Jednostka | R3 | S3 | Sceptyczny odbiór |
|---|---|---|---|
| def:vector-measure15b (9–20) | PASS | PASS | PASS |
| def:vector-variation15b (22–38) | PASS | PASS | PASS |
| prop:variation-measure15b (40–94) | PASS | PASS | PASS |
| rtpc:prop:variation-minimal (96–142) | PASS | PASS | PASS |
| rtpc:lem:vector-variation-ac (146–165) | PASS | PASS | PASS |
| rtpc:ex:constant-direction-vector-measure (167–193) | PASS | PASS | PASS 1+1 |

Próby podważenia definicji: nie podstawiono słabej addytywności za normową ani zbieżności jednego szeregu bez właściwego warunku na wszystkie rozłączne rodziny. Definicja jawnie obejmuje każdy ciąg parami rozłączny, a więc także dowolną permutację rodziny. Dopisanie pustych zbiorów jest dozwolone (ich przecięcia są puste), a wartość m(pusty)=0 podana jawnie. Brak miary skalarnej na przestrzeni mierzalnej nie blokuje definicji. Wariacja może przyjąć nieskończoność mimo skończonych norm poszczególnych wartości m; zakres [0,∞] nie narzuca z góry ograniczoności. Pusta dziedzina, zbiór pusty, przestrzeń X={0} i zerowa miara wektorowa nie powodują pustej rodziny podziałów ani nieokreślonego supremum.

Addytywność: sprawdzono dwa zagrożenia w dolnym oszacowaniu: nieskończoną wariację pojedynczego A_i oraz nieskończoną sumę samych skończonych wariacji. W pierwszym przypadku do podziału A_i dołącza się jego mierzalne dopełnienie w A i można przekroczyć dowolną skończoną granicę; w drugim oszacowanie każdej sumy częściowej uzyskane przez skończony wybór podziałów i błąd epsilon/N wystarcza do nieskończonego wyniku. Nie zakłada się osiągania supremum. W górnym oszacowaniu rodzina B_j∩A_n pokrywa B_j przy ustalonym j, a przy ustalonym n tworzy skończony mierzalny podział A_n; puste przecięcia dopuszczono. Normowa addytywność uzasadnia przejście nierówności trójkąta z sum częściowych do granicy. Zamiana kolejności nieujemnych sum jest legalna także przy nieskończoności. Nie użyto addytywności wariacji do dowodzenia jej własnej addytywności; wartość w pustym zbiorze pochodzi bezpośrednio z definicji.

Minimalność: sprawdzono, czy dominacja wyłącznie na całym S wystarcza — teza poprawnie wymaga jej dla każdego A. Jednoelementowy podział dowodzi dominacji przez |m|, a addytywność dowolnej dodatniej miary dominującej kontroluje każdy podział, również dla miary o wartości nieskończonej. Istnienie najmniejszej miary wynika z poprzedniego twierdzenia, nie z nieuzasadnionego infimum rodziny miar. Dla obrazu przez operator ciągłość jest konieczna w przejściu granic normowych i została zapewniona ograniczonością; wspólne ciało zapewnia właściwą liniowość. Oddzielny przypadek L=0 usuwa nieokreślone 0·∞; dodatnia norma operatora pozwala na nierówność także gdy |m|(A)=∞.

Bezwzględna ciągłość: nie użyto błędnej implikacji m(A)=0 ⇒ |m|(A)=0. Hipoteza dotyczy wszystkich zbiorów zerowych μ, dlatego każdy mierzalny podzbiór A o μ(A)=0 ma zerowy obraz m. Nie potrzeba zupełności μ ani skończoności tej miary. Teza jest jawnie ograniczona do bezwzględnej ciągłości w sensie zbiorów zerowych; nie przypisuje automatycznie jednostajnej kontroli małych miar przy nieskończonej wariacji.

Przykład stałego kierunku: wykorzystano udokumentowany rachunek z audytu naprawczego i pierwszej stabilizacji, bez ponawiania. Sprawdzono jego hipotezy i adekwatność rozpisania: skończoność dodatniej μ wyklucza nieskończone współczynniki i odejmowanie ∞−∞, także przy v=0; argument rozłącznych zbiorów daje zbieżność normową, a nie tylko skalarną; wzór wariacji wynika z udokumentowanej równości dla każdego podziału, nie z wybranej szczególnej partycji. Warunek μ(A)=0 oraz przypadek v=0 rozliczono jawnie. Wartość wariacji jest skończona na S. Brak luki merytorycznej, szczegółowości i typu obiektów; przykład kończy ścieżkę 1+1.

Dwa jawne cele odsyłaczy (def:vector-measure15b, prop:variation-measure15b) występują w tej samej identycznej partii i są poprawnie stosowane; 2/2 źródłowo, nie resolver wykonawczy. Bilans środowisk PASS, trzy dowody, jeden przykład. Bez nowych defektów i zmian źródła.

Bloby czterech rejestrów i inwentaryzacji zgodne z poprzednim punktem: audit_registry e95a92bdde4f8d0cd52973f4f08c889e7a209137, global_library_inventory 1deb72582abc1ec39260ceee144f60eae62b734b, example_detail_audit fd0aa5adc4a5b2b33d6e98fb0c02ff5e29854283, global_detail_audit d59356875d946e62d0a42fc1ef1e808ad268d114. Bez zmian rejestrów; formalne E3/DG-01 i CI/PDF pozostają otwarte. Nie ponawiano żadnej zakończonej stabilizacji.

Stabilizacje teorii 49/49 i 39/39 dowodów, pierwszy odczyt przykładów 11/11. Sceptyczny odbiór: 6/60 jednostek, 5/49 teorii, 3/39 dowodów i 1/11 przykładów; R3/S3 6/6 w bieżącym zakresie.

**RTPC-27 — Następnie:** sceptyczny odbiór sekcji 1, partia 2 — miara generowana przez całkę Bochnera, równość wariacji z całką normy oraz przykład nieskończonej wariacji. Dwie jednostki, jeden dowód, jeden przykład. Bez ponawiania partii 1 ani historycznych rachunków.
