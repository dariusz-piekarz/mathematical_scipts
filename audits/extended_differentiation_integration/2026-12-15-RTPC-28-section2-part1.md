# RTPC-28 — audyt naprawczy sekcji 2, partia 1 (15.12.2026)

Przydział RTPC-DK01-28-2026-12-15; bez ponawiania sekcji 1. Blob wejściowy 5ae52d60080e915b3d1fae24e8ae2b33c35fbe28 zgodny z raportem partii 2. Commity naprawcze 6ff3c6db4d93ecbba4108fa39898d62704cf37fd, cc6ea6fbb21dc8605e2b547e268e78ee0af3c556; blob końcowy 32d36aff191755436c46b4900dc7ceec431f1ed8.

- def:ac-curve15b i kontekst sekcji: S3 — jawna sigma-algebra Lebesgue'a, definicja pochodnej normowej, typ krzywej Lipschitza. R3 — definicja AC i implikacje Lipschitz => AC => ciągłość poprawne.
- thm:bochner-lebesgue-differentiation15b: R3 — wyjaśniono zastosowanie twierdzenia skalarnego na R przez przedłużenie zerem; przy ustalonym punkcie wewnętrznym jednostronne przedziały są zawarte w symetrycznych i mają połowę długości. Przeliczalny zbiór wyjątkowy, aproksymacja w L1 i nierówność trójkąta dają granicę; AC wynika z bezwzględnej ciągłości całki normy. S3 — dziedziny, przedstawiciele, indeksy, dopuszczalne przyrosty.
- thm:ac-curve-representation15b: R3 — skończona wariacja i AC funkcji wariacji, konstrukcja miary skalarnej z nieujemnej gęstości, przybliżanie przez algebrę przedziałową, niezależność rozszerzenia i addytywność; uzupełniono argument rozłączniania aproksymacji i addytywności przeliczalnej, przypadek t=a, zastosowanie skalarnego Newtona–Leibniza do części rzeczywistej i urojonej. Bez RNP: mierzalna granica ilorazów, dominacja przez pochodną wariacji, rozdzielanie punktów przez funkcjonały. S3 — jawne typy i zakresy wariacji, miar, algebry, ilorazów i funkcjonałów.
- rtpc:cor:ac-curve-exact-variation: R3 — górne oszacowanie przez normę całki, dolne przez pochodną funkcji wariacji; jawnie wskazano AC krzywej i zależności. S3 — pełne hipotezy i kwantyfikacja przedziałów, notacja wariacji i zmienne całkowania.

Cztery jednostki, trzy dowody, zero przykładów. Statyczna kontrola: etykiety zachowane, środowiska zbilansowane, zmiany ograniczone do partii. Cele lokalne w RTPC-22 (0fd7a8e40ecd2149f495e405b1580a33b9b29aff) i RTPC-28; GMT-02::thm:lebesgue-diff-25 potwierdzony w blobie 3cc5e673bc5ea8f56ccdfecd205765d024695342. RTPC-27 9e3e3c4ddb940d4f6d9f3fd16984dd8030a05e77 bez zmian. Nie wykonano pełnego resolvera ani CI/PDF.

Stan: audyt naprawczy 11/36 jednostek, 9/27 dowodów, 1/5 przykładów. Naprawy R3/S3, nie czysty odczyt stabilizacyjny; 0/2. DG-01 in_progress, E0, bez awansu rejestrów i formalizacji. Rozszerzenie rachunku funkcyjnego pozostaje w zatwierdzonym planie.

**RTPC-28 — Następnie:** audyt naprawczy sekcji 2, partia 2 — lemat FTC dla krzywej Lipschitza z pochodną normową i lemat dzielenia miary bezatomowej; dwa lematy i dwa dowody. Następnie osobno charakteryzacja RNP przez krzywe Lipschitza. Bez ponawiania wcześniejszych partii.
