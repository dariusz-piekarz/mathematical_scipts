# RTPC-17 — stabilizacja delty 4 (13.12.2026)

Przydział RTPC-17, kontynuacja delty 3, odczyt dwóch poprawek i sekcji 7–9. Baza f856e7caa0efe3679462d10e56334da8eb7067ce, wejściowy blob 5d0f92c23cfc2664075eaa38dba145e85887e53c, wyjściowy 72208e8feab3dc4efc91b63307376c4ea37b93b6. AGENTS i standardy DG-01, DK-01, E3, CI, terminologia, plan globalny, instrukcja pilotażu odczytane. Porównanie aktualnego drzewa z raportami partii 1–5: zgodne AM2-15 50ec063f8b7734a15a1aba5a0fb1a6d9ce8e82ac, AM2-16 8616b2a5f08b3069255c4002af7d06c8ef7041bf, RTPC-19 51341770d4d6620f1c60dfcf1fdd1163994032d6, RTPC-22 94417400b0fcad227a04be0c1ed4be4e743748a7, FA-10 b274553bd95a29c9ef8ee594b1460a25a1951c81, FA-12 1054d3936c5cb3977bf7075087c242ea97add9e7, FA-13 a929412e3ed8784163d6fd3101c468d518a836a3. Bez zmian ich źródeł.

## Lokalny odczyt delty 3 — 2/2

| Jednostka | R3 | S3 | Dowód odczytu |
|---|---|---|---|
| thm:l1-gateaux14 | PASS | PASS | Oba ogony ograniczone przez sumowalny ciąg modułów h_n, m niezależne od t; granica skończonej sumy, jawne e_n i sgn, niezerowe x_n zapewnia niezerowy mianownik w kontrprzykładzie Frécheta. Zachowany historyczny rachunek. |
| lem:ftc-banach14 | PASS | PASS | F'=L(F,R) ma normę operatorową, skalarna funkcja ciągła na podprzedziale, różniczkowalna we wnętrzu; Hahn–Banach daje normę przez supremum, zupełność wyłącznie w konstrukcji całki. |

Jeden czysty odczyt po zmianie; nie nadano brakującej pełnej ścieżki 2+1 RTPC.

## Sekcje 7–9 — odczyt jednostkowy

| Jednostka | R3 | S3 | Rozliczenie |
|---|---|---|---|
| thm:hilbert-norm14 | PASS | PASS | Rzeczywista struktura także dla zespolonego H, reszta kwadratowa, funkcja pierwiastka w dodatnim punkcie, przypadki 0 i H=0. |
| def:gradient14 | PASS | defekt → korekta | Druga część wymaga jawnego otwartego U, punktu x i różniczkowalności Frécheta w strukturze rzeczywistej; poprawiono bez zmiany definicji. |
| ex:quadratic-energy14 | PASS | defekt → korekta | H nie jest ciałem skalarów; jawne K, konwencja iloczynu skalarnego i znaczenie samosprzężoności. Zachowany rachunek oraz argument o gęstym i domkniętym obrazie. |
| ex:integral-functional14 | PASS | PASS | Nie wymaga miary skończonej, iloczyn L1 przez Cauchy'ego–Schwarza, reszta kwadratowa, gradient w rzeczywistym L2. |
| def:complex-differentiability14 | PASS | PASS | Ograniczony operator C-liniowy, iloraz dla z niezerowego z całej płaszczyzny, lokalna kula i reszta, E=0, jednoznaczność. |
| prop:complex-real14 | PASS | PASS | Drugi czysty odczyt po delcie 2; jedyność pochodnej rzeczywistej, test A(ih)=iA(h), brak zmiany normy. |
| ex:complex-nonholomorphic14 | PASS | PASS | Sceptyczne potwierdzenie po delcie 2: dla z≠0 kierunek h=z daje 2|z|²>0, obraz rzeczywisty nie może być obrazem niezerowego operatora C-liniowego; z=0 reszta |h|². Sprzężenie nie spełnia testu na i. Nie przeliczano historycznych testów. |
| def:weak-curve-derivative14 | PASS | PASS | Drugi czysty odczyt po delcie 2; realne przyrosty przy obu ciałach, rozdzielanie przez X' i przez ewaluacje na Y, brak wymogu ciągłości. |
| thm:scalar-curve-derivative14 | PASS | PASS | Banach–Steinhaus osobno na X' i Y, ograniczoność funkcjonału z jednego ciągu, pełna granica z hipotezy o wszystkich skalaryzacjach; słaba pochodna dokładnie w obrazie J_X. |
| prop:weak-to-strong-derivative14 | PASS | defekt → korekta | Jawnie w(t) należy do Y'; całka w rzeczywistej strukturze także dla przestrzeni zespolonych, ewaluacje przechodzą przez granice sum; znaki przy h<0 i ciągłość pochodnej. |
| ex:weak-not-norm-derivative14 | PASS | defekt → korekta | Jawne znaczenie e_n i sufitu przed wykorzystaniem; jednostkowe normy ilorazów, słaba granica zero przez reprezentację Riesza, ciągłość tylko w zerze. |
| ex:scalar-not-weak-derivative14 | PASS | PASS | Parowanie liniowe c0 z l1, pełna granica sum częściowych, ciąg samych jedynek nie w c0; ewaluacja współrzędna wyklucza pochodną słabą. |
| def:bastiani14 | PASS | PASS | Hausdorff gwarantuje jedyność, otwarta dziedzina określa ilorazy, wspólna ciągłość na U×E, bez normowalności. |
| prop:bastiani-linear14 | PASS | PASS | Drugi czysty odczyt po delcie 2; skalarne całkowanie, jednostajna zbieżność na odcinku z wypukłości otoczenia, Hahn–Banach rozdziela punkty; brak całkowania w F. |
| rtpc:prop:bastiani-comparison | PASS | PASS | Lokalna ograniczoność norm Df i wspólna ciągłość; w skończonym wymiarze oszacowanie przez normy funkcjonałów współrzędnych, punktowe kryterium Gâteaux bez zupełności; przypadek E=0. |
| rtpc:ex:bastiani-not-frechet | PASS | PASS | f przyjmuje wartości w c0; ogon kontrolowany przez 2|h_j|, część skończona zbiega, ciągłość wspólna z normy operatora ≤1; kierunki a_j e_j wykluczają jednostajność. |
| uwaga końcowa | PASS | PASS | Rozróżnienie rachunku w normowanych i lokalnie wypukłych przestrzeniach, zachowany cel w RTPC-22. |

13/17 czystych odczytów jednostek, 4/17 konieczne korekty lokalne do odbioru po zapisie; nie przypisano im czystego odczytu na nowym blobie. 3 jednostki teoretyczne z delty 2 uzyskały drugi czysty odczyt. Przykład zespolony: 1+1, łączny merytoryczny odbiór 6/11 jawnych przykładów. Trzy dalsze przykłady uzyskały pierwszy czysty odczyt (L2, c0/skalaryzacje i Bastiani); dwa wymagają odczytu po korekcie. Nie powtarzano historycznych obliczeń ani AM2.

## Technika

Na commicie f856e7c: 49119662377 FA-14 migrated, 49119662516 regresje migracji, 49119662538 resolver — completed/success. Grading terminology 49119662506 success, 49119669656 failure; nieustalona przyczyna drugiego przebiegu, nie przypisano jej RTPC. Na aktualnym nowym blobie brak zakończonego odbioru CI/PDF. Zachowano wszystkie 57 etykiet, wszystkie odsyłacze i parowanie środowisk; brak lokalnego checkoutu. E3/DG-01 otwarte.

Następnie: lokalny odbiór czterech korekt, sceptyczny odbiór trzech jednostek z drugim odczytem i trzech przykładów z pierwszym czystym odczytem, uzupełnienie brakujących odczytów sekcji 5–9. Bez ponawiania zamkniętych jednostek ani matematyki AM2. Po domknięciu merytorycznym odbiór techniczny i PDF.
