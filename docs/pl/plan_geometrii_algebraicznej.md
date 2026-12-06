# Plan rozszerzenia geometrii algebraicznej

**Obowiązująca procedura i aktualność:** [AGENTS.md](../../AGENTS.md) określa aktualne zasady audytów, stabilizacji, integracji i CI/PDF. Dawne instrukcje proceduralne oraz datowane statusy poniżej są zapisem historycznym; nie ustanawiają dodatkowych bramek ani nie zastępują aktualnych rejestrów [E3](../../catalog/example_detail_audit.json) i [DG-01](../../catalog/global_detail_audit.json). Aktualną numerację i aktywne źródła należy ustalać z katalogu książek. Zachować szczególne zatwierdzone wymagania tematyczne i techniczne, o ile nie kolidują z nowszymi decyzjami.

Zatwierdzony 26.11.2026. Realizacja dopiero po ukończeniu podstawowych tomów i ich audytów. Numeracja robocza, nie zmienia obecnego katalogu.

## Tom I — klasyczna geometria algebraiczna
Zachować rozdziały 00–10: pierścienie, geometria afiniczna i rzutowa, osobliwości krzywych, algebra przemienna i snopy, rozdmuchania, powierzchnie, przecięcia i klasy Cherna, geometria biwymierna, analityfikacja i GAGA, topologia i Hodge.

## Tom II — schematy i kohomologia
11. Schematy: sklejanie, punkty generyczne, zredukowanie, całkowitość, noetherowskość.
12. Morfizmy: właściwe, rozdzielone, skończone, płaskie, gładkie, étale, zmiana bazy.
13. Snopy quasi-koherentne i koherentne, obrazy proste i odwrotne, wiązki wektorowe.
14. Kohomologia snopów, funktory pochodne, twierdzenia i dualność Serre'a, zmiana bazy. **Włączono do tomu II 04.12.2026; odbiór zintegrowanego CI i PDF otwarty.**
15. Dywizory Weila i Cartiera, grupy Picarda, snopy refleksyjne. **04.12.2026: włączono dywizory, grupy Picarda i snopy refleksyjne po odbiorze merytorycznym E3/DG-01; CI i PDF tomu II otwarte. Wiązki obfite opracowano w ALG-16.**
16. Proj, wielomian Hilberta, zanurzenia rzutowe, wiązki obfite. **05.12.2026: włączono do tomu II po merytorycznym 2+1 i sceptycznym odbiorze E3/DG-01; CI i PDF oczekują.**
17. Geometria lokalna: regularność, normalność, Cohen–Macaulay, Gorenstein. **05.12.2026: dodano do tomu II po merytorycznym 2+1 i sceptycznym odbiorze E3/DG-01; dedykowany CI i wizualny odbiór PDF PASS, ponowne potwierdzenie grafu aplikacji oczekuje.**
18. Rodziny płaskie, degeneracje, podstawy deformacji. **05.12.2026: włączono do tomu II po merytorycznym 2+1 i odbiorze E3/DG-01 (13 przykładów, 34 dowody); CI, graf aplikacji i PDF oczekują.**
19. Odmiany abelowe, jakobiany, izogenie, polaryzacje, odmiany dualne. **05.12.2026: włączono do tomu II po odbiorze merytorycznym (17 przykładów, 53 dowody); formalne E3/DG-01, CI, graf aplikacji i PDF oczekują.**
20. Grupy algebraiczne, reduktywność, działania i przestrzenie jednorodne.
21. Geometria toryczna, stożki, wachlarze, wielościany.

## Tom III — geometria zaawansowana
22. Teoria deformacji i kompleks kotangensowy.
23. Schematy Hilberta i Quot.
24. Moduli krzywych.
25. Moduli wiązek wektorowych.
26. Geometryczna teoria niezmienników (GIT).
27. Stosy Artina i Deligne'a–Mumforda.
33. Wyższy program modeli minimalnych i teoria Moriego.
34. Klasyfikacja osobliwości.
35. Geometria Fano i Calabiego–Yau.
36. Geometria enumeratywna i rachunek Schuberta.
37. Algebraiczna K-teoria.
38. Kategorie pochodne snopów koherentnych.
41. Geometria tropikalna.

## Tom IV — geometria arytmetyczna i współczesna
28. Kohomologia étale i algebraiczna grupa podstawowa.
29. Algebraiczna kohomologia de Rhama.
30. Kohomologia krystaliczna.
31. Geometria arytmetyczna i schematy nad Z.
32. Krzywe nad ciałami skończonymi i hipotezy Weila.
39. Motywy i kohomologia motywiczna.
40. Pochodna geometria algebraiczna.
42. Geometria niearchimedesowa: przestrzenie sztywne, Berkovicha i adyczne.

## Koordynacja ALG-20 (06.12.2026)

**Aktywny przydział:** 06.12.2026 użytkownik potwierdził, że żaden inny czat nie modyfikuje geometrii algebraicznej. Wyłączny przydział ALG-20 przejmuje bieżąca rozmowa, która zakończyła pełny odczyt 36 sekcji i konsolidację uwag na aktualnym blobie `35afb4bd2249efba096f82806e5d46f7cf95e105`. Poprzedni przydział zostaje zastąpiony. Pozostałe sesje nie zapisują ALG-20; ALG-21 pozostaje odroczony do odbioru ALG-20. Zachowujemy historię wcześniejszych commitów, bez revertu.

**Granice rozdziałów:** ALG-20 jest właścicielem podstaw schematów grupowych, reprezentacji i działań algebraicznych, orbit i ilorazów jednorodnych, radykałów, reduktywności, podgrup Borela i parabolicznych, maksymalnych torów, struktury pierwiastkowej, rozkładu Bruhata i rozkładu Leviego. Podstawowe komórki Schuberta i ich domknięcia pozostają tutaj jako geometria przestrzeni jednorodnych; rachunek przecięć i enumeratywny rachunek Schuberta należą do ALG-36. Geometria toryczna (stożki, wachlarze, wielościany) należy do ALG-21, ilorazy GIT do ALG-26. Nie powielać abstrakcyjnej teorii algebr Liego (LIE) ani ogólnej teorii reprezentacji. Nie rozszerzać samodzielnie planu o nowe rozdziały.

**Kolejność:** najpierw uzgodnienie istniejącego szkicu ALG-20, usunięcie powtórzeń z zachowaniem etykiet, uporządkowanie zależności i sprawdzenie brakujących wyników w ustalonym zakresie. Następnie zakończenie tworzenia, audyt naprawczy, stabilizacja (+2), odbiór E3/DG-01, integracja i odbiór techniczny. Globalny audyt całego ALG dopiero po zakończeniu uzgodnionej rozbudowy.

**Bieżący etap (06.12.2026):** po pierwszym odczycie 36 sekcji zapisano partię poprawek w szkicu (`e70f4d6ad7fe67910677145016aa9cecbca6c2e3`, blob `6f5c51cad1291feb667831d0a444d84d40c58768`): centralizatory macierzowe, przykład Frobeniusa, regularność odwzorowania do PGL₂, kontrakcje schematowe w randze jeden, definicja centralnej izogenii, odsyłacze i terminologia. Zachowano wszystkie 259 etykiet. Pozostaje weryfikacja pozostałych uwag, w tym źródła opisu typu C₂, oraz ponowny odczyt sekcji 5–6 i 19–20 i zakresu zmienionego w tej partii. Nie zaliczono czystych odczytów, E3/DG-01 ani odbioru technicznego na nowym blobie.

**Kolejny odczyt naprawczy:** ponownie przeczytano sekcje 5–6 i 19–20. Dodano wcześniejszą definicję rangi torusa oraz odsyłacze; istniejący przykład typu C₂ rozwinięto o gładkość, reduktywność, maksymalność torusa i rachunek wag bez dzielenia przez dwa, z jawnym źródłem spójności grup symplektycznych (Milne 2.44). Aktualny commit `f6df51f71dc46e633a4cd73f7e98179f0b0fbd13`, blob `a1670f73ba9244273360b4f0f5600445b706169f`. Kontrola strukturalna i lokalnych etykiet PASS (259). Pozostaje odczyt wszystkich zmienionych fragmentów, następnie pełne czyste odczyty zgodnie z AGENTS.md; bez formalnego E3/DG-01 i bez kompilacji.

**Kontrola zmian po odczycie naprawczym:** porównano szkic z blobem `3b64d80ab7dd01c49a6afc4eda7143c058807808` i odczytano zmienione bloki sekcji 22–36, w tym konstrukcję morfizmu do PGL₂ i izogenię w randze jeden, dowód kontrakcji nad dowolną algebrą oraz przykład Sp₄. Uzupełniono schematową zgodność działania na prostej rzutowej i jawne zależności dowodowe; poprawiono notację rangi torusa i język. Commit `b0b2248cefd64df608a31729c94630626c246ddc`, aktualny blob `31beaebe846d842aceba44bc9ae54f99a5ff1aa8`. Zachowano 259 etykiet, 36 sekcji, bilans środowisk i lokalne cele odsyłaczy. Nie zaliczono czystego odczytu (konieczne poprawki). Następnie odczyt stabilizacyjny pierwszej partii sekcji 1–4 na aktualnych źródłach, z wykorzystaniem dotychczasowych udokumentowanych odczytów niezmienionego zakresu; osobny odbiór E3/DG-01 i techniczny pozostają otwarte.

**Odczyt sekcji 1–4 (06.12.2026):** przed poprawkami porównano 1041 wierszy z blobem `3b64d80ab7dd01c49a6afc4eda7143c058807808` (identyczne), przeczytano 23 jednostki, w tym 10 dowodów i 6 przykładów. Zweryfikowano zależności AA-03 (`46d02659ef36db23bcc2cc68f95999673a5ad36a`), ALG-17 (`99497485480622f6a5ba2af3eb9146d916bb6eb6`), ALG-19 (`1fd41293caa8024a513e6275efa6aa979bbc5403`). Uzupełniono definicję torsora fppf i przeniesiono opis pokrycia przed pierwsze użycie; przypomniano grupy addytywną i multiplikatywną, dodano odsyłacze do ALG-17 i ALG-19. W sekcji 16 pozostawiono odsyłacz do wcześniejszego opisu pokryć. Commit `faeb104c352a4808acaa786e871e04c142f4e57b`, blob `f9b0a4198d09867de87836659952a068b01b64e4`. 259 etykiet, bilans środowisk i lokalne odsyłacze PASS. Odczyt naprawczy, nie czysty; następnie ponowny odczyt zmienionych fragmentów sekcji 1, 4 i 16 oraz stabilizacja sekcji 5–8. Bez formalnego odbioru i kompilacji.

**Odczyt sekcji 5–8 (06.12.2026):** odczytano 1301 wierszy, 33 jednostki (18 dowodów, 7 przykładów), identyczne z odpowiednimi sekcjami blobu `31beaebe846d842aceba44bc9ae54f99a5ff1aa8` przed bieżącymi poprawkami. Ponownie odczytano zmienione fragmenty sekcji 1, 4 i 16 z poprzedniej iteracji; nie wykryto błędu w definicji torsora i jej zastosowaniu. Uzupełniono definicję μ_n przed użyciem, notację w konstrukcji algebry Liego, uzasadnienie surjektywności Frobeniusa na k-punktach, odsyłacz do AA-17 (`b15987f20c458a3c1ac64ba62edd548f10af2563`), rachunki w przykładach i dowód formalnych tożsamości wykładniczo-logarytmicznych. Zweryfikowano etykietę LIE-02 na blobie `15839b6ae12f38bbd0ea6b0423f058d08915d0a0`. Commit `be23b92d3b7c7a7bff1157c6bd8a1f708e0a23b2`, blob `ddcce60689d052f9b5644c6f51f844354ef92df3`. Kontrola strukturalna PASS, zachowano 259 etykiet, brak nowych przykładów. Odczyt naprawczy, nie czysty. Konflikt zapisu na gałęzi z równoległymi commitami AT-19 rozwiązano przez ponowne sprawdzenie niezmienionego źródła i planu przed zapisem. Następnie odczyt sekcji 9–12 oraz zmienionych fragmentów sekcji 1 i 5–8. Bez formalnego odbioru i kompilacji.

**Odczyt sekcji 9–12 (06.12.2026):** odczytano 941 wierszy, 22 jednostki (11 dowodów, 6 przykładów), identyczne z odpowiednimi sekcjami wersji `f9b0a4198d09867de87836659952a068b01b64e4` przed bieżącymi poprawkami. Ponownie odczytano zmienione fragmenty sekcji 1 i 5–8, bez nowych koniecznych poprawek. Uściślono definicję domkniętego szeregu pochodnego i komutatora podgrup, hipotezy twierdzenia Chevalleya, wzór na wymiar włókna generycznego oraz przykłady działania Frobeniusa i GL₂ na prostej rzutowej. W aktualnym ALG-12 (blob `af684ec0835a528e895e07805d4a25257a7bdb53`) nie znaleziono przypisywanego mu twierdzenia o konstruowalności obrazów. Zastąpiono błędne wskazanie sprawdzonymi źródłami zewnętrznymi The Stacks Project, Tag 054K, 00P0, 05F7. Do uzgodnienia z użytkownikiem: uzupełnienie kanonicznego ALG-12 o odpowiednie twierdzenia i dowody, następnie zastąpienie odsyłaczy zewnętrznych wewnętrznymi; nie modyfikowano ALG-12. Commit `14d2a6ba40c58239ec2b91b4c0f2db4818d7f2ab`, blob `ac1b06d0e1e59215cc00af696adb846e973bd623`. Zachowano wszystkie 259 etykiet, bilans środowisk i lokalne cele odsyłaczy PASS. Odczyt naprawczy, nie czysty. Następnie sekcje 13–16 i ponowny odczyt poprawionych fragmentów 9–12. Bez formalnego odbioru i kompilacji.

**Odczyt sekcji 13–16 (06.12.2026):** odczytano 967 wierszy, 19 jednostek (8 dowodów, 6 przykładów), identyczne z odpowiednimi sekcjami wersji `ddcce60689d052f9b5644c6f51f844354ef92df3` przed poprawkami. Ponownie odczytano zmienione fragmenty 9–12, zweryfikowano zewnętrzne źródła 054K, 00P0, 05F7 i usunięto dwuznaczny zaimek w sekcji 10. Uściślono funktor grassmannianu i flag, wskazano źródło twierdzeń o reprezentowalności i zanurzeniu Plückera (Görtz, Algebraic Geometry 3, 2023/24, tw. 5.9–5.10), zweryfikowano odsyłacz do Segre'a w ALG-16 (blob `be2c6dc74a77c5958f813b2b8f46c142f45676f7`) oraz definicje systemu i bazy pierwiastków w LIE-01 (blob `14300490b7d76c9588a2ad1ca0e9ad3cbb7c59ec`). Przeniesiono definicję snopa ilorazowego fppf przed pierwsze użycie, zachowując etykietę definicji przestrzeni jednorodnej; doprecyzowano izomorfizm snopów, Ad(g), notację kopierwiastków oraz źródła generycznej płaskości i zstępowania gładkości (Stacks, 0529 i 02YJ). Commit `1854fbf385c83f1262133d700a0f7cc6765bc58b`, blob `7aa59480de2bf9b130f4be975000102921f9d1b9`. Zachowano wszystkie 259 etykiet i 36 sekcji; bilans środowisk i lokalne cele odsyłaczy PASS. Odczyt naprawczy, nie czysty. Następnie sekcje 17–20 i ponowny odczyt zmienionych fragmentów 10 oraz 13–16. Bez nowych przykładów, formalnego odbioru i kompilacji.

**Odczyt sekcji 17–20 (06.12.2026):** odczytano 1112 wierszy, 19 jednostek (14 dowodów, 2 przykłady). Porównano z wersją `ac1b06d0e1e59215cc00af696adb846e973bd623`: sekcje 17–20 były identyczne; odczytano zmieniony zakres 10 i 13–16. Uzupełniono jawne zależności dowodu ogólnego twierdzenia Borela, warunek pokrycia fpqc i źródło zstępowania skończoności (Stacks, lemat 35.23.25), odsyłacze do ALG-12 (blob `af684ec0835a528e895e07805d4a25257a7bdb53`), definicję podwójnej warstwy bocznej, centralizatora schematowego oraz uzasadnienie struktury uzupełnionego pierścienia lokalnego (Stacks, Tag 0C0S). Rozwinięto istniejący przykład PGL₂ o wcześniejszą definicję, reduktywność, maksymalność torusa i rachunek algebry Liego i wag w każdej charakterystyce. Commit `4254a6fe36fe41acf97ace74c3a110f06eec76c9`, blob `35afb4bd2249efba096f82806e5d46f7cf95e105`. Zachowano wszystkie 259 etykiet i 36 sekcji; bilans środowisk i lokalne cele odsyłaczy PASS. Odczyt naprawczy, nie czysty. Następnie sekcje 21–24 i ponowny odczyt zmienionych fragmentów 17–20. Bez nowych przykładów, formalnego odbioru i kompilacji.

## Zasady realizacji
Najpierw inwentaryzacja sekcji i dowodów obecnych rozdziałów, zwłaszcza 04–10. Nie dublować Spec, Proj, płaskości, kohomologii Čecha, Riemanna–Rocha, dywizorów, GAGA, Hodge'a ani programu modeli minimalnych powierzchni. Korzystać z algebry abstrakcyjnej (moduły, lokalizacje, algebra przemienna, Galois, reprezentacje), teorii kategorii (Yoneda, sprzężenia, kategorie abelowe i funktory pochodne), topologii algebraicznej (kohomologia, dualności, ciągi spektralne), geometrii różniczkowej (wiązki, klasy charakterystyczne), algebry liniowej (tensory, Grassmanniany), logiki (teoria modeli ciał) i analizy funkcjonalnej. Zachować kanoniczne etykiety, współdzielić rozdziały lub stosować odsyłacze. Ustalić ostateczną numerację i zależności przed integracją tomów. Priorytet: pełna teoria schematów w duchu Hartshorne'a i Grothendiecka. Każdy rozdział: szczegółowe dowody, przykłady, kontrprzykłady, rysunki, audyty do stabilizacji, niezależny audyt kontrolny, CI i inspekcja PDF. Zapis planu nie oznacza implementacji ani stabilizacji.
