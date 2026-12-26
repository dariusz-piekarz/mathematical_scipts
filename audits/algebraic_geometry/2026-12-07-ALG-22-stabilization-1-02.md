# ALG-22 — pierwsza stabilizacja, partia 02 (07.12.2026)

Zakres §6–10, wiersze 481–1080, 11 bloków proof, dwa rachunki w jednym środowisku przykładu. Blob szkicu 7cf7644591267d4d1a3522cee2bb40dedd7487f8. Porównanie całego zakresu z blobem po repair-02 ad5286de16caa32c0984d941e89c5d069e769da3: identyczność tekstu. Czysty odczyt, bez zmian TeX.

## Teoria — pierwszy odczyt 1/2
- §6 (cotangent-low-ext): rezolucja wolna U wklejona do F w stopniu zero daje kompleks, gdyż rho zeruje obraz E1; jądro mapy Q→C jest dokładne także w stopniu -1. Q jest ograniczony z góry i rzutowy. W Hom^0 brak brzegów, a cykle odpowiadają derywacjom zanikającym na I; w Hom^1 faktoryzacja przez U jest jednoznaczna i brzegi są dokładnie obrazem delta, niezależnie od znaku. Ostrzeżenie o wyższych Ext poprawne.
- §7 (cotangent-complex-terms, cotangent-truncation, cotangent-full-low-ext): sprawdzono typy ścian i degeneracji oraz obie tożsamości counit i koasocjatywność na generatorach. Augmentacje respektują bilansowanie tensora. Pary (i,j) i (j-1,i) wyczerpują składniki kwadratu różniczki o przeciwnych znakach; suma prosta baz różniczek pozostaje wolna po zmianie pierścienia. Obcięcie dolne jest ilorazem przez obraz w -1, a górne jądrem w -2; trójkąt obcięć i zanik Ext^j dla j<2 dają izomorfizmy w stopniach 0,1. Nie zastępuje się pełnego kompleksu dwuwyrazowym przy wyższych Ext.
- §8 (cotangent-transitivity, cotangent-transitivity-cohomology): mapy rezolucji są zgodne z augmentacjami, model wolny ograniczony z góry oblicza pochodny tensor bez założenia płaskości B. Kolejność strzałek w trójkącie i przesunięcie +1 poprawne. H^0 pierwszego wyrazu jest zwykłym tensorem kojądra dzięki prawostronnej dokładności; H^1 znika z ograniczenia stopni.
- §9 (cotangent-base-change, cotangent-smooth, cotangent-smooth-ext): zanik wyższych Tor daje dokładnie hipotezę quasi-izomorfizmu pochodnego tensora ze zwykłym. Płaskość którejkolwiek strony wystarcza. Gładkość daje moduł różniczek skończenie generowany rzutowy w stopniu zero; étale daje zero. Wyższe Ext zanikają dla dowolnego M w przypadku afinicznym.
- §10 (cotangent-lci, cotangent-lci-ext): regularność ciągu daje koszulową regularność; trójkąt dla R→P→A ogranicza kohomologię do -1,0. Prawostronna dokładność tensora ciągu prezentującego I oraz zerowanie macierzy relacji modulo I dają wolność I/I² bez hipotezy lokalności; przypadek c=0 również poprawny. Różniczka jest macierzą pochodnych, a Hom do M daje jej transponowane działanie, z nieszkodliwym znakiem. Lokalny argument o stożku daje amplitudę [-1,0].

## Przykłady — czysty audyt 1/1
Wcześniejsza weryfikacja rachunkowa repair-02 pozostaje ważna: identyczny zakres i pięć identycznych blobów zależności. Nie powtarzano rachunków od podstaw. Oceniono kompletność i rolę obu rozwiązań:
- Punkt podwójny: regularność x², rozdzielenie charakterystyk 2 i różnych od 2, jądro i obraz mnożenia przez 2x, H^-1, H^0, Ext^1 i Ext^2 podane z uzasadnieniem. Powiązanie z ALG-18 nie zastępuje nowego wyniku o pełnym kompleksie.
- Kontrprzykład zmiany bazy: określono oba homomorfizmy, zwykły tensor, kompleksy k[1] i 0 oraz różnicę w kohomologii; izomorfizm modułu konormalnego i dokładność rezolucji przez mnożenie t są jawnie uzasadnione. Warunek Tor nie zachodzi. Brak koniecznych uzupełnień. Sceptyczny odbiór obu rachunków pozostaje otwarty.

## Źródła i zależności
Ponownie odczytano Stacks Project: 08PL, 00S0, 08RB, 08QX, 08QQ, 08R5, 08R2, 00T7, 08SH, 062F. Sformułowania i hipotezy używanych wyników zgodne; pozostają wynikami cytowanymi, nie samodzielnymi pełnymi dowodami.
Pięć blobów zgodnych z repair-02: ALG-12 af684ec0835a528e895e07805d4a25257a7bdb53; ALG-18 974c9e0b9f9134f498789319f0b907cd36e4335d; KAT-24 9cde627131db132316eaf3b358343638bbdfbed8; KAT-25 b6833370d6c9516933fcb97d2fc9dd79b0f3cfd8; KAT-33 68f0c4ec35ce6c337f75640407dad74159e84166. Wszystkie 10 kwalifikowanych wystąpień ma istniejące etykiety w tych źródłach.

Teoria: 10/15 sekcji, 19/29 dowodów po pierwszej stabilizacji. Druga i sceptyczna 0/15. Przykłady: 3/3 czysty audyt, 0/3 sceptyczny. Bez nowych rysunków, integracji, pełnego audytu archiwów, CI, PDF i formalnych E3/DG-01. Następna partia §11–15.
