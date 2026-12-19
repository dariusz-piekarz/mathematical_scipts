# AZ1-50 — przygotowanie materiału i jeden audyt naprawczy

16.12.2026. Przydział właściciela AZ I do drafts/pl/complex_analysis_i/50-funkcje-specjalne-i-przedluzenia.tex, planu i lokalnych raportów. Zakres użytkownika 38,39,47–50 (40–46 wyłączone). Gałąź robocza po AZ1-49, rodzic ec80a1ce0ff1e519aec511bf788fcec205d8706c; nie jest aktywacją. Migawka ITER6 196ab9b8bb945faa5a8b8649b0cd9b7016e4ccee. Odczytane wytyczne AGENTS i aktualne plany, DG-01, E3, DK-01, CI, standard terminologiczny, rejestry.

## Pokrycie i właściciele
AM1-35 zachowuje rzeczywiste funkcje Gaussa/Kummera, J_n, Ai/Bi, W0/W−1, Li_s; nie powtarzamy teorii rzeczywistej ani przykładów. AM1-32/33 zachowują reguły całek niewłaściwych i parametrycznych. AZ1-32/33 są właścicielami kontynuacji i liniowych układów holomorficznych; AZ1-47 jest właścicielem Gamma/Beta, odbicia i całkowitej odwrotności, AZ1-48 dzeta. Celowany odczyt HA-18, PDE-06, PDE-31: potencjały Bessela, nierówność Bessela i zastosowania operatorowe nie stanowią analitycznej teorii Jν,Yν. Wyszukiwanie tekstowe gałęzi domyślnej nie zwróciło trafień; pełna historyczna kwerenda archiwów niepotwierdzona, nie jest to dowód nieistnienia historycznego odpowiednika.
Zakres: 5 sekcji (Gauss/Kummer, Bessel J i Y, Airy, Lambert, polilogarytm); 14 jednostek, 11 dowodów, 0 nowych samodzielnych przykładów. Nie rozwijamy pełnej klasyfikacji wszystkich gałęzi Lamberta ani monodromii hipergeometrycznej poza zakresem. Dla W−1 rozliczono lokalne połączenie z gałęzią rzeczywistą w punkcie rozgałęzienia; bez deklaracji globalnej gałęzi na nieuzgodnionej dziedzinie.

## Jeden audyt naprawczy
Wejście 323e502e0a8bf5c3e195069c4b0e9523e69b8720, blob e7a67fff8217d798af15370d37476c3ce1ccf9e1; wynik a7247b781b470cbaa0ee212a0705d7c43712a297, blob aecec4d161d2e2c70f488d708880ac020aee935e.
1. Całki Eulera i polilogarytmu: zamiast niedopasowanego twierdzenia o całce na półprostej z regularnym początkiem, zastosowano holomorficzność całek na odciętych przedziałach i lokalnie jednostajną granicę Weierstrassa (obie osobliwości końcowe). 
2. Rozpisano indukcję współczynników uogólnionego szeregu dwumianowego przez pochodne; dookreślono holomorficzność Log.
3. Lambert: jawny Arg, zwykła funkcja cot, zastąpienie csc przez 1/sin², kwalifikacja argumentu i residuów przy zmianie zmiennej lokalnej; wybrano q bliskie dodatniej q(0).
4. Typ wrońskianu i identyfikacja funkcji L_{s,m} przy przesunięciu parametru polilogarytmu. Kontrpróby: zakończenie szeregu przy niedodatnich parametrach, c nie może być niedodatnią liczbą całkowitą; przypadek ν ujemne całkowite i ν=0 nie dopuszcza dzielenia przez ν+m; punkt -1/e wymaga dwóch lokalnych pierwiastków, a Re s≤0 nie pozwala bezpośrednio użyć całki.

Kontrola statyczna: 15 etykiet unikatowych, 3/3 lokalne odsyłacze, 25/25 kwalifikowanych wystąpień (23 różne cele), środowiska poprawnie zagnieżdżone. Dwa lokalne przebiegi pdflatex -draftmode z zastępczą definicją atlasref i minimalną preambułą: bez błędów, overfull i niezdefiniowanych odsyłaczy lokalnych. Nie powstał produkcyjny PDF ani wynik CI/resolvera. SHA256 źródła 17835c5c38b2726f43991cadef9171df6eb05cca2580c0b647b9fe3d5a4c00b5.

| ID | Blob | Odbiór |
|---|---|---|
| AZ1-33 | 6ae05d109a1cc8a1c19b9f329b676438d25e307e | E3/DG-01 zgodne |
| AZ1-03 | 6a7235de1819226b60878f91af8cbda40b2aefe2 | E3/DG-01 zgodne |
| AM1-35 | ce8f40ece57be8591bc63454696748098dbfe00a | Historyczne E3/DG-01 z consolidation_revalidation na aktualnym blobie |
| AZ1-11 | d65646d3192f9a5a5396e7f7d8767c84af357ffe | E3/DG-01 zgodne |
| AZ1-47 | 2463c21cb3aed6b15874f02835dd8fb0d13cc932 | Szkic, zgodny blob i raporty E3/DG-01 oraz S3/R3 z 16.12; formalny odbiór techniczny otwarty |
| AZ1-48 | 323c3aaab6365c814e92eab87adaf6e0fad4b1bc | Szkic, zgodny blob i raporty E3/DG-01 oraz S3/R3 z 16.12; formalny odbiór techniczny otwarty |
| AZ1-09 | a4d65eb2a4b36b2d7c34be313b291b8da818c559 | E3/DG-01 zgodne |
| AZ1-16 | d1a4fdb4883d3250f72366190751fe294fb2c04e | E3/DG-01 zgodne |
| AZ1-17 | aa153a8726c57a1bdf4af6525a0ca5960f13293b | E3/DG-01 zgodne |
7/7 aktywnych bezpośrednich blobów gałęzi zgodnych z migawką ITER6, 2/2 bezpośrednie zależności szkicowe zgodne z odbiorami na tej gałęzi. Nie nadawano formalnych statusów AZ1-50; odbiór techniczny i pełny graf centralnie.
