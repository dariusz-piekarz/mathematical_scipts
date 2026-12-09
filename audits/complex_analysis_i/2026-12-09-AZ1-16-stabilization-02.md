# AZ1-16 — domknięcie pierwszej stabilizacji, druga stabilizacja teorii i sceptyczny odbiór przykładów

Źródło wejściowe i wyjściowe: d1a4fdb4883d3250f72366190751fe294fb2c04e. Plan wejściowy 1f4a98122f5531af9376e1adcbb802c22c369ded; AGENTS.md 618c1b2f9e100ef6d42383c81d6e18c3a866d656. Ponownie pobrano procedury i rejestry, raport stabilization-01 (07cd175acce3ca2221c1e7f647fa6fe1c8772efd). Wszystkie 7 bezpośrednich blobów zależności zgodne z repair-01. Gałąź az1-integration-2026-12-08, zakres wyłącznie AZ1-16.

## Domknięcie odczytu pierwszego
Odrębnie odczytano wiersze 451–490, w tym poprawioną uwagę 477–485. Hipotezy twierdzenia o biegunie dowolnego rzędu przywołane jawnie, m>1 całkowity, h holomorficzne przedłużenie iloczynu na D(c,r); funkcja h(c) niezerowa nie wymusza niezerowości pochodnej. Przykład biegun o zerowym residuum potwierdza możliwość. Styk z uwagą o osobliwości istotnej i wnioskiem o biegunie prostym poprawny. R3 PASS, S3 PASS. Pierwsza stabilizacja domknięta 20/20 grup.

## Druga stabilizacja teorii — odrębny pełny odczyt
| Grupa | R3 | S3 | Kontrola |
|---|---|---|---|
| Konwencje | PASS | PASS | Metryka odziedziczona, otwartość i spójność obszaru, typy O i M, parametryzacja okręgu oraz wspólny kontekst. |
| az1:def:residue | PASS | PASS | Dwa szeregi Laurenta i jednoznaczność na kole nakłutym, współczynnik o indeksie −1. |
| az1:prop:residue-integral | PASS | PASS | Promienie dodatnie i mniejsze od r; wspólny okrąg t/2 również przy t=min(r,s). |
| Rozszerzenie lokalnego residuum | PASS | PASS | Nie wymaga holomorficzności w c ani na całym W; ograniczenie do koła ma wartości skończone; niezależność wyboru. |
| az1:prop:residue-linearity | PASS | PASS | Skalary zespolone, wspólne koło, liniowość całki również przy zerowym skalarze. |
| az1:prop:residue-vanishing i uwaga | PASS | PASS | Ujemne współczynniki zanikają dla osobliwości usuwalnej; indeks pochodnej −1 pochodzi od n=0 i ma współczynnik zero. Nie ma nieuprawnionej implikacji odwrotnej. |
| az1:cor:residue-local-primitive | PASS | PASS | Każda droga zamknięta w kole nakłutym; indeks dobrze określony; równoważności, test na dodatnim okręgu. |
| Kontekst sekcji 2 | PASS | PASS | Jawne odziedziczenie c,r,f i współczynników. |
| az1:thm:residue-pole-formula | PASS | PASS | Charakterystyka bieguna gwarantuje przedłużenie na pełne koło; gęstość zapewnia jednoznaczność; przesunięcie indeksów daje współczynnik b_{m−1}. |
| az1:cor:residue-simple-pole i uwaga | PASS | PASS | m=1, 0!, ciągłość, niezerowość; poprawiona uwaga osobno ustala m>1 i h. |
| az1:thm:residue-quotient-simple-zero | PASS | PASS | v(c)=0, v'(c)≠0; rozkład bez zer czynnika q, dowolny dopuszczalny s i wspólny promień; H(c)≠0 daje biegun, H(c)=0 daje przedłużenie przez szereg K, obejmuje H≡0. |
| Uwaga o osobliwości istotnej | PASS | PASS | Współczynnik Laurenta lub całka, brak założenia skończonej części osobliwej. |
| Kontekst cyklu | PASS | PASS | Z-moduł na drogach, brzeg zero, indeks całkowity poza śladem; całka na ciągłych funkcjach śladu. |
| az1:thm:residue-theorem | PASS | PASS | U dowolnie otwarty, S względnie domknięty bez skupień; K domknięty i ograniczony, zawarty w U przez warunek indeksu; S∩K skończony. Dobór rozłącznych kół z zapasem, cykl Lambda z całkowitymi współczynnikami, indeks zero na dopełnieniu U\\S, poprawna dziedzina globalnego Cauchy'ego; cykl i suma puste uwzględnione. |
| az1:cor:meromorphic-residue-theorem | PASS | PASS | Zbiór biegunów spełnia hipotezy S, również gdy F jest zerowa; całka dotyczy ograniczenia o wartościach skończonych. |
| Kontekst zewnętrza | PASS | PASS | V_R dla każdego dodatniego skończonego R; inwersja jest określona na kole nakłutym. |
| az1:def:residue-infinity i lokalność | PASS | PASS | Holomorficzność g, zgodność po ograniczeniu na V_T, rozszerzenie do W i niezależność R. |
| az1:prop:residue-infinity-integral | PASS | PASS | Obie drogi C^1, pochodna inwersji i odwrócenie orientacji, oba znaki rozliczone, Laurent na pierścieniu o zewnętrznym promieniu ∞. |
| Uwaga o osobliwości w ∞ | PASS | PASS | Dopuszczona istotna, residuum nie jest zwykłym residuum złożenia z inwersją. |
| az1:thm:sum-residues-infinity i końcowa uwaga | PASS | PASS | S skończony, zewnętrze i lokalne koła istnieją, indeks dużego okręgu równy 1, znak minus, S pusty. Wersja wymierna przez ograniczenie do skończonych wartości; nie stosuje się do nieograniczonych biegunów. |

Druga stabilizacja 20/20 grup, 11/11 dowodów, bez zmian. Sceptyczny odczyt teorii pozostaje odrębny.

## Sceptyczny odbiór przykładów (1+1)
| Etykieta | R3 | S3 | Próba podważenia hipotez i rozwiązania |
|---|---|---|---|
| az1:ex:pole-zero-residue | PASS | PASS | Ujemny współczynnik rzędu 2 pozostaje, brak współczynnika −1 nie oznacza usuwalności. |
| az1:ex:essential-residue | PASS | PASS | Wykładnicza jest całkowita, podstawienie tylko dla z≠0, rozwinięcie ma nieskończenie wiele ujemnych wyrazów, promień całki wewnątrz koła. |
| az1:ex:residue-simple-pole | PASS | PASS | Drugie zero poza kołem, mianownik ma proste zero i licznik nie znika; brak skracania zmieniającego rząd. |
| az1:ex:residue-higher-pole | PASS | PASS | Funkcja pomocnicza jest holomorficzna i niezerowa w zerze, rząd dokładnie 3, użyta pochodna rzędu 2. |
| az1:ex:residue-cycle-indices | PASS | PASS | Drogi zamknięte, ślady unikają obu osobliwości, współczynniki cyklu całkowite, ujemny współczynnik nie oznacza dodatniego obiegu; U=C, brak dodatkowego warunku brzegowego. |
| az1:ex:residue-infinity-sign | PASS | PASS | Złożenie z inwersją samo jest regularne, lecz czynnik w^{-2} zmienia residuum; promień ρ>1 i dodatnia orientacja. |
| az1:ex:sum-residues-rational | PASS | PASS | Dwa różne proste bieguny bez skróceń; V_2 wolne od osobliwości, czynnik 1−w² niezerowy na wskazanym kole, h(0)≠0, właściwa konwencja znaku i kompletna suma. |

Sceptyczny odbiór 7/7. Rachunki z repair-01 zachowano, nie przeliczano ponownie. Nie wykryto nowego defektu wymagającego poprawki. Odbiór merytoryczny przykładów 1+1 zakończony; formalne E3 wymaga odbioru technicznego.

## Statyka i ograniczenia
21 unikatowych etykiet, 32/32 odsyłaczy lokalnych, 38 kwalifikowanych wystąpień i 28/28 różnych celów w 7 zgodnych źródłach. Środowiska poprawnie zagnieżdżone. Nie zmieniono źródła, wcześniejsza kontrola kolizji z 14 aktywnymi rozdziałami pozostaje historycznym dowodem na sprawdzonych wejściach. Nie uruchomiono wykonawczego resolvera, CLI standardów, pełnej kontroli archiwów ani CI/PDF. Bez aktywacji i zmian ITER6, bez formalnych awansów DK-01/E3/DG-01. Następnie odrębny sceptyczny odbiór 20 grup teorii, wykorzystując oba czyste odczyty i odbiór przykładów.
