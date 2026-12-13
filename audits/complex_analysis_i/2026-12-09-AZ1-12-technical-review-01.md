# AZ I — AZ1-12, odbiór techniczny i korekta jednego akapitu

CI 48359305475 na fe0127cc58461a7be2e404dcf5c149649f199134: shared-listings i az1-ch01 zakończone success, 11/11 zestawów testów, trzy przebiegi pdflatex i przesłanie artefaktu PASS. Artefakt 16310398846, head_sha zgodny. Odczyt AUX: AZ1-12 jest rozdziałem 11, drukowana s. 93, fizyczna s. 96. PDF 109 stron (poprzedni 96). AUX/TOC przebiegów 2 i 3 mają identyczne sumy. 242 odsyłacze wewnętrzne nazwane, 396 nazwanych celów, wszystkie odsyłacze mają istniejące cele, wszystkie cele na prawidłowych stronach. Brak niezdefiniowanych odsyłaczy i błędów LaTeX. Jedno ostrzeżenie overfull 0.58522 pt w AZ1-12, linie 1380–1407.

Porównanie rastrów MuPDF w skali 0,5 z artefaktem 16308691700: 22 strony identyczne pikselowo w tej skali, pozostałe 87 obejrzano w ośmiu montażach, w tym wszystkie 14 nowych stron 96–109. Rysunek 3.2 poprawnie umieszczony na fizycznej s. 25, poprzedni nadmierny odstęp usunięty. Krótkie końce rozdziałów 7 i 9 są naturalnymi końcami tekstu przed kolejnym rozdziałem; nie wymagają sztucznego rozciągania ani kolejnego wymuszenia łamania. Oględziny w montażu nie wykazały nakładania ani obcięcia tekstu. Odbiór poprzednich dziesięciu rozdziałów PASS na następujących blobach:
- AZ1-01: 99a844b81bb8d224104e155350ca3988dcb67e85
- AZ1-02: 8d1392addfd1cf0d1d09bc99e1d18166f2df25e0
- AZ1-03: 6a7235de1819226b60878f91af8cbda40b2aefe2
- AZ1-05: 6222a5802e34522ed653c221130382be4ec78243
- AZ1-06: eab47f367439aabfbadbf3b7351e2b7886b2ed31
- AZ1-08: 364977f823fb630b0b4527625b960e003c1d8ba8
- AZ1-09: a4d65eb2a4b36b2d7c34be313b291b8da818c559
- AZ1-10: fc45bb597160c6dbfff3f1b79ed2557c43bc3c7c
- AZ1-11: d65646d3192f9a5a5396e7f7d8767c84af357ffe
- AZ1-07: 0d5943891f4f73a96bde6b81d0f84c0c32684ed4

AZ1-12: CI i kontrola odsyłaczy PASS, jedna kosmetyczna usterka składu. Aby usunąć ostrzeżenie, w dowodzie Loomana–Menchoffa dodano wyłącznie pusty wiersz po zdaniu określającym prostokąt R. Znormalizowanie białych znaków oraz odwrócenie zmiany potwierdzają identyczność całej treści. Stary blob 82335b419a849c91613bae086a7d007a291f69df, nowy 360ad0e9d427630fa55ae1cd3c04f2f97b3b87c2. Zsynchronizowano szkic i aktywne źródło; nie zmieniono etykiet, odsyłaczy, dowodów, hipotez ani testów. Nie zerować matematycznego 2+1. Odbiór końcowy PDF nowego blobu wymaga potwierdzenia po kolejnym CI. Nowa kompilacja nie jest warunkiem pisania AZ1-13. Centralne rejestry i formalne statusy bez awansów, ITER6 bez zmian.
