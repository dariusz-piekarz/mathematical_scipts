# DA-15 — diagnostyka R3/S3, naprawy i celowany odbiór dowodu tensorowego

2026-12-09. Właściciel DA. Punkt wejścia ce4341e69c6d81b2d749005487838ed62406cbe3, szkic c1b107b8cec340d4b9382d274d50a3f5feddbbc5; punkt końcowy zmian źródła fc6f9a5f7c4c5bd862ae9d12fb9a7e00ca673670, blob 7ec4985fff71419e4ad6057ca3cdc62dd4017500. Odczyt wszystkich siedmiu sekcji, 14 etykietowanych jednostek (bez etykiety rozdziału) i tekstu ciągłego. 43 celowane zamiany w czterech commitach (29+5+2+7). Zachowano wszystkie 15 etykiet i 23 wystąpienia odsyłaczy oraz osiem dowodów. Nie zmieniano aktywnych rozdziałów.

## Diagnostyka i zakres napraw
R3 i S3 poniżej opisują stan wejściowy. „Naprawiono” nie oznacza czystego odczytu po ostatniej zmianie ani formalnego DK-01. Jednostki zmienione w szkicu bez formalnych E3/DG-01 wymagają odrębnych czystych odczytów zmienionego zakresu, z zachowaniem dowodów i zgodnych odczytów.

| Jednostka | R3 | S3 | Naprawa / zakres |
|---|---|---|---|
| da:def:differential-module | defekt | defekt | Trywialność nie zależy od prezentacji jako K^n; izomorfizm, rząd i globalny kontekst. |
| da:st:differential-module-matrix | PASS | defekt | Typy obu modułów, ich rzędy i ustalone bazy; macierz morfizmu. |
| da:st:differential-modules-abelian | PASS | defekt | H:M→N i W jako podmoduł M; iloraz M/W. |
| da:st:differential-modules-tensor | PASS | defekt | Jawne kwantyfikatory, jednoznaczność operatorów, C-liniowość i kanoniczny izomorfizm End(1) z C. Dowód identyczny. |
| da:lem:horizontal-independence | PASS | defekt | V jako moduł nad E, dowolna rodzina pozioma, rozróżnienie od M_E. |
| da:lem:trivial-subquotients | PASS | defekt | n nieujemne całkowite, W nad E, jawna projekcja współrzędnych. |
| da:thm:solution-functor | PASS | defekt | Ustalone rozszerzenie E/K i działanie funktora na morfizmach. |
| da:thm:pv-solution-equivariance | PASS | defekt | Działanie na N_E, nie tylko M_E; związane a,v,σ; jawne C-punkty, B i jego tensory w kontekście. |
| da:def:neutral-tannakian | PASS | defekt | Dowolne C, jednostka, kanoniczny izomorfizm algebr i istotna małość. |
| da:thm:tannakian-reconstruction | PASS | defekt | T i C jawnie, wynik nadal cytowany, bez pozorowania dowodu. |
| da:thm:pv-tannakian-equivalence | PASS | defekt | K,D,M,E,G i znaczenie kategorii generowanej; przemienna C-algebra z jedynką oraz obiekt i izomorfizm w przenoszeniu automorfizmu. |
| da:ex:rank-one-tensor | PASS | defekt | Typ a,b, baza i pełna reguła operatora; odróżnienie działania na generatorze od mnożenia liniowego na module. |
| da:ex:nonsplit-differential-extension | PASS | defekt | Baza standardowa, morfizmy w D_K, typy f,u,v i Laurent. |
| da:ex:determinant-tensor | defekt | defekt | Właściwe warunki tr A=0, C algebraicznie domknięte, E/K PV, U, G, M_σ; jawne relacje alternujące i operator na wektorze bazowym. |

Tekst ciągły: wprowadzenie K,D,C — S3 doprecyzowano zakres; kategoria D_K i odsyłacze KAT — bez naprawy; rozszerzenie skalarów i poziome elementy — S3 doprecyzowano E/K,M; wprowadzenie G, B, funktora punktów — S3 doprecyzowano n, zmienne, sumy skończone i homomorfizmy z jedynką; ω_S i Aut^⊗ — S3 doprecyzowano T,ω, regułę funktora oraz warunki na składowych; granice zakresu — bez naprawy. Dalsza weryfikacja całego zmienionego zakresu pozostaje otwarta.

## Celowany dowód tensorowy
Pierwszy czysty odczyt uzupełnienia dwuliniowości zachowany z 2026-12-09-DA-15-resumption-tensor-01.md. Drugi odczyt na 3c6725c99ec25adb57a7a1cde9d405309665c58c: PASS — oba obrazy relacji równoważącej zawierają ten sam składnik D(f)m⊗n; addytywne generatory zapewniają jednoznaczność operatora. Funkcjonał po zastosowaniu operatora jest K-liniowy, ponieważ składniki D(f)ℓ(m) się redukują. Dla c∈C morfizmy są zamknięte na cH, a obie strony dwuliniowości są K-liniowe i zgodne na tensorach prostych. H⊗J i H* komutują z odpowiednimi operatorami. 

Odrębny celowany sceptyczny odczyt na e08e984f92994dd173b9296bd55288f0e7bec8c9: PASS dla dowodu; operator nie jest mylnie traktowany jako K-liniowy; dokładność nad ciałem i zachowanie jąder/kojąder, zgodność koherencji przez zapominanie operatora, ewaluacja i koewaluacja przez endomorfizm identycznościowy również dla modułu zerowego (pusta suma to identyczność zera), a komutowanie mnożenia przez a z D równoważne Da=0 (podstawienie 1); identyfikacja End(1) zachowuje dodawanie i składanie. Nie wymaga się, by K=C. C-dwuliniowość tensora morfizmów jest dokładnie własnością potrzebną do neutralności. Zmienione sformułowanie ujawnia już dowiedzione własności i nie zmienia dowodu; jego pierwszy odczyt lokalny jest czysty, odrębny dalszy odbiór sformułowania i zmienionych kontekstów pozostaje otwarty. Późniejsze 7 zamian nie dotyczy bloku tensorowego. Nie deklaruje się formalnego DG-01 ani DK-01.

Zależności: na fc6f9a5f7c4c5bd862ae9d12fb9a7e00ca673670 wszystkie cztery KAT-19–22 i DA-01/05 mają te same bloby co w raporcie wznowienia; zachowano jego odczyt siedmiu tez DA. Końcowa odpowiedniość: dokładność, wierność, C-liniowość, sztywność i End(1) wynikają z właściwych poprzednich jednostek; istotna surjektywność i rekonstrukcja grupy pozostają jawnymi wynikami zewnętrznymi. Pełna lokalna rewalidacja zmienionej odpowiedniości i definicji neutralności otwarta. Bez ponawiania historycznej kontroli cytowań.

Kontrola statyczna po pierwszych zamianach: środowiska domknięte, etykiety i odsyłacze zgodne; kolejne zamiany nie dodają środowisk, etykiet ani odsyłaczy. Brak checkoutu, bez wykonawczego P2/P3, CI/PDF, integracji, zmian manifestu lub formalnych rejestrów aktywnego DA-01–14. Następnie: czysty odczyt zmienionych sformułowań/tekstów i dotkniętych dowodów, przykłady 1+1 oraz preflight integracji.
