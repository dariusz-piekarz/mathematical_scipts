# AM2 — przekrojowa naprawa aktualizacji tytułów (04.12.2026)

Dokończenie kontroli regresji Plotly 6.5.2 dla sześciu rozdziałów z wcześniejszymi otwartymi uwagami. W lokalnych, wcześniej wygenerowanych rekonstrukcjach HTML uruchomiono świeżą stronę Chromium/Playwright dla każdego wykresu. Bezpośrednio wywołano Plotly.update z argumentami trzech kroków suwaka (pierwszy, środkowy, ostatni), zastępując stary klucz title przez title.text. W każdym przypadku sprawdzono _fullLayout.title.text względem oczekiwanego tekstu i brak wyjątku. Wynik 27/27, brak pageerror.

| Rozdział | Listing | Próby |
|---|---|---:|
| AM2-20 | am2_20_hessian, am2_17_saddle | 6/6 |
| AM2-22 | am2_22_local_implicit | 3/3 |
| AM2-23 | am2_20_rank | 3/3 |
| AM2-29 | am2_29_lebesgue, am2_26_layers | 6/6 |
| AM2-30 | am2_30_sections, am2_30_curvilinear_cells | 6/6 |
| AM2-31 | am2_27_tubes | 3/3 |

W szczególności pięć listingów AM2-29–31, poprzednio zgłaszających 'container is not an object', po poprawionej aktualizacji na świeżym dokumencie nie zgłosiło wyjątku (15/15). Nie jest to dowód poprawnego renderowania 3D. AM2-22: niezależny wyjątek w animacji przekrojów am2_19_implicit pozostaje otwarty.

Zapisano wyłącznie poprawki prezentacyjne: klucz title.text dla dziewięciu listingów, dodatkowo zgodny ze stanem początkowym tytuł hesjanu i lokalnej funkcji uwikłanej. Bez zmiany wzorów, przykładów i etykiet.

| AM2 | Commit | Poprzedni blob | Nowy blob |
|---|---|---|---|
| 20 | 88f46ac0f4589485d26421f240d0a41474a3f0a6 | 1cb06e9d73e1ab9b84b54e03954380d5ae08c250 | fc5e8de55ae8e72efedf147d38cd1b0910c34988 |
| 22 | 18ef7219188d5cd7b9fe625efe272e0df7e0056a | ade47f5eb33875c9e4809c6000c8951007234812 | 86b8e3a8ab04390318c3026aa5146b41b5d79f6d |
| 23 | 479855ad8a9e601cf6628106dfdab159fdb607a5 | 730c9ab4e3075d44f0f80aba2f023931f53bdfa6 | 9ea449ea097f424d49dc950112b9ca718e022732 |
| 29 | fd3c755e041dc364718a10a791ee6788e4ddfeb0 | 7ae6e234a5474244f9f2dcf4d6830d974758027a | 35a935eaccc2ea3a39bd3d79272dbccfbaff94ea |
| 30 | da6bb3c7cb63ac958c2d821ff47434f623209f80 | 4e60dc6a42f34cdd53c31aff96609a19524c2439 | 41c3fdc8c4243461c7390879b9b590f94d4c3e2c |
| 31 | 6d2707faaa345f446b7c338c754ec45ab1f2eae4 | 9ddeadbd7d41180afb6870fb2cc45726fae98f35 | 08b079144be9d2469bcf99b0ae25fe4c56e90398 |

Test dotyczy argumentów API w odtworzonych HTML, nie fizycznego ruchu suwaków ani ponownego wygenerowania wszystkich zmienionych źródeł. Pozostały aktualny CI/PDF, integracja czytnika, WebGL, formalny odbiór E3. 

## Kontrola końcowa źródeł
Ponownie odczytano wszystkie 40 rozdziałów (44 listingi lstlisting) z aktualnej gałęzi po poprawkach. Wyszukano warianty dict(title=...), słownik z kluczem title i odczyty tego klucza. Nie znaleziono pozostałych aktualizacji suwaków z nieprawidłowym tekstowym kluczem title. Pozostałe dopasowania to poprawne tytuły osi i pasków kolorów oraz zagnieżdżony obiekt {title:{text:...}} w AM2-14, sprawdzony wcześniej w teście callbacku. Kontrola statyczna wzorca nie zastępuje testu integracji czytnika, renderowania WebGL ani nowego CI/PDF.
