# RTPC-28 — audyt naprawczy sekcji 2, partia 3 (15.12.2026)

Przydział RTPC-DK01-28-2026-12-15; kontynuacja raportu 2026-12-15-RTPC-28-section2-part2.md, bez ponawiania poprzednich partii. Blob wejściowy 911c05a087dcaa435b22f3f494dffddcaabd7200.
Blob końcowy bd89cec8400a85623949cb79daa2e08f2cb493ef, commit a8d09b99fca5804b5af1ffdd9bf68e7dca670779.

## thm:rnp-lipschitz15b — sformułowanie i dowód podstawowy

R3: jawne odsyłacze dla (1) => (2) => (3), redukcja do wariacji dla dowolnej dodatniej skończonej miary, przypadek wariacji zerowej. Dla b(P) sprawdzono oszacowanie 2L i b(R) <= 2b(P) przy rozdrobnieniu. Gdy infimum jest zerowe, zagnieżdżone podziały dają ciąg Cauchy'ego; rozdrobnienie przez dowolny mierzalny zbiór i jego dopełnienie zachowuje całkę na tym zbiorze. Uzupełniono przejście do pierwotnej miary przez skalarną gęstość, mierzalnego przedstawiciela i funkcjonały rozdzielające punkty.
W przypadku dodatniego infimum zachowano konstrukcję przedziałową: każdy przedział jest najpierw dzielony na połowy, następnie proporcjonalnie do dodatnich miar komórek potomnych. Nie wymaga to bezatomowości miary. Doprecyzowano sumę długości, zachowanie średnich i indeksy. Jednostajna granica krzywych Lipschitza ma pochodną prawie wszędzie na mocy (3), po przeskalowaniu. Poza przeliczalnym zbiorem końców ilorazy siecznych na kurczących się przedziałach dążą do pochodnej; norma różnic kolejnych funkcji prostych dąży do zera prawie wszędzie i jest ograniczona przez 2. Zbieżność zmajoryzowana przeczy dodatniemu dolnemu oszacowaniu. Nie stwierdzono potrzeby zmiany strategii dowodu.

S3: doprecyzowano miarę, kwantyfikację punktów różniczkowalności, podziały i rozdrobnienia, typy gęstości, krzywych i funkcjonałów, zbiór wyjątkowy oraz zapis całek Bochnera. Etykieta zachowana. Zmieniono tylko sformułowanie i dowód podstawowy, dowód alternatywny znakowo niezmieniony.

Kontrola statyczna: jedno twierdzenie, jeden proof, środowiska zbilansowane, etykiety zachowane; cztery cele odsyłaczy potwierdzone w RTPC-28 i RTPC-22 (0fd7a8e40ecd2149f495e405b1580a33b9b29aff). RTPC-27 9e3e3c4ddb940d4f6d9f3fd16984dd8030a05e77. Bez globalnego resolvera i CI/PDF.

Stan: 14/36 jednostek objętych audytem naprawczym (13 w całości, bieżące twierdzenie z jednym z dwóch dowodów), 12/27 dowodów, 1/5 przykładów. R3/S3 naprawy, nie czysty odczyt stabilizacyjny, 0/2. DG-01 in_progress, E0.

**RTPC-28 — Następnie:** audyt naprawczy sekcji 2, partia 4 — alternatywny dowód implikacji (3) => (1) przez część bezatomową, w tym rozkład atomowy, konstrukcja przedziałowa i odzyskanie gęstości. Bez ponawiania dowodu podstawowego.
