# AM2-01 — kontrola DG-01, pierwszy odczyt (04.12.2026)

Źródło: `chapters/pl/mathematical_analysis_ii/01-przestrzenie-unormowane-i-banacha.tex`, blob `be60dab9dcee873b96a9b8927abfc8a216c0618a`. Odczytano całość źródła i aktualny AGENTS.md, standard DG-01, reguły audytu i plan lokalny. Oddzielny audyt przykładów E nie jest powtarzany.

| Jednostka | Kontrola |
|---|---|
| def:banach12, ma2:thm:metric | Aksjomaty metryki, symetria z jednorodności, odwrotna nierówność trójkąta, ograniczoność zbieżnych skalarów, ciągłość działań w metryce produktowej. |
| ma2:thm:equiv | Obie inkluzje kul, oba kierunki zbieżności i warunku Cauchy'ego; przeniesienie zupełności. |
| ma2:thm:finite | Osobny przypadek wymiaru zero; zwartość sfery maksimum w K^d (także C^d); dodatniość minimum z różnowartościowości T; zbieżność skończenie wielu współrzędnych. |
| prop:operator-norm12 | Skalowanie do małej kuli, supremum na kuli domkniętej, przypadek skalaru zero, konstrukcja punktowej granicy operatorów, liniowość, ograniczoność i zbieżność w normie. |
| ma2:thm:closed | Oba kierunki, użycie indukowanej metryki i jednoznaczności granicy. |
| def:sequence-spaces12, lem:holder-seq12 | Young przez minimum funkcji, przypadki zerowe, p=1 i q=infinity; sumy częściowe i ich ograniczenie. |
| thm:seq-banach12 | Domknięcie na działania, Hölder zastosowany do w o wykładniku sprzężonym; granica współrzędnych i skończonych sum; p=infinity osobno, domkniętość c0, obcięcia oraz odległość od c00. |
| ma2:thm:bounded | Aksjomaty normy supremum, punktowa granica, jednolita kontrola błędu; niepustość S potrzebna w odwrotnym kierunku. |
| ma2:thm:continuous | Ograniczoność na zbiorze zwartym, podprzestrzeń, argument epsilon/3 i zupełność. |

Nie wykryto błędnej tezy ani nieprawidłowego wyniku rachunku. Stwierdzono jednak dwie rzeczy wymagające dopracowania przed czystym odbiorem:
1. W dowodzie thm:seq-banach12 przejście od wypukłości t^p do oszacowania |x_j+y_j|^p <= 2^{p-1}(|x_j|^p+|y_j|^p) pozostaje zbyt skrótowe w świetle DG-01. Jawnie zastosować monotoniczność, wypukłość w środku odcinka oraz pomnożenie przez 2^p; wskazać podstawę wypukłości dla p>1, także ciągłość w zerze. Nie jest to nowy przykład.
2. Opis rysunku norm 3D sugeruje używanie parametryzacji radialnej do wszystkich trzech powierzchni. Kod używa jej tylko dla sfery, a ośmiościan i sześcian buduje z dokładnych ścian i krawędzi. Wymaga ujednolicenia opisu z kodem, bez zmiany geometrii.

Poprzednie dowody E obejmują dwa oznaczone przykłady; w tym odczycie dodatkowo sprawdzono ich rolę w strukturze rozdziału i rachunek normy euklidesowej w tekście ciągłym. Nie nadawano nowego statusu E3. Do kolejnego etapu pozostają sprawdzenie dokładnych celów zewnętrznych (ciągłość, zwartość, Cauchy–Schwarz, pochodna potęgi i wypukłość), wskazane korekty, lekkie testy statyczne, pełne 2+1 i odbiór techniczny. W bieżącej iteracji bez zmian TeX; nie zaliczono czystego audytu. Aktualny CI 47358911318 był in_progress; nie przypisano jego wyniku do zmienionych źródeł.
