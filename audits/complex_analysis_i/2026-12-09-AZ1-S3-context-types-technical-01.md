# AZ I — zbiorczy odbiór techniczny kontroli S3, etap 1

CI 48348526624 completed success na cbede1af4053a677767fb72ebf273abea628944f; artefakt 16308691700 (head_sha zgodny), az1-ch01 i shared-listings PASS, wszystkie 10 zestawów testów i kompilacja PASS. Wersja dokumentacji d27af6f48e6ef40ce7a3002519d18eeb9042d6aa nie zmieniła aktywnych źródeł. Bloby objęte odbiorem CI:
- AZ1-01: 99a844b81bb8d224104e155350ca3988dcb67e85
- AZ1-02: 8d1392addfd1cf0d1d09bc99e1d18166f2df25e0
- AZ1-03: 9145e9aacb6b6c731006cd1145e7c0a1a4cdbdde
- AZ1-05: 6222a5802e34522ed653c221130382be4ec78243
- AZ1-06: eab47f367439aabfbadbf3b7351e2b7886b2ed31
- AZ1-08: 364977f823fb630b0b4527625b960e003c1d8ba8
- AZ1-09: a4d65eb2a4b36b2d7c34be313b291b8da818c559
- AZ1-10: fc45bb597160c6dbfff3f1b79ed2557c43bc3c7c
- AZ1-11: d65646d3192f9a5a5396e7f7d8767c84af357ffe
- AZ1-07: 0d5943891f4f73a96bde6b81d0f84c0c32684ed4

PDF 96 stron fizycznych (poprzednio 92, artefakt 16300200471). AUX i TOC przebiegów 2 i 3 identyczne; w logu brak błędów LaTeX, niezdefiniowanych odsyłaczy i ostrzeżeń overfull/underfull. 216 wewnętrznych odsyłaczy nazwanych, 350 nazwanych celów, brak nieistniejących nazw i nieprawidłowych stron docelowych. Obejrzano wszystkie 96 stron w sześciu montażach MuPDF; nie stwierdzono obcięcia tekstu ani nakładania. Zmiana układu po dopisaniu kontekstów: strona fizyczna 25 (drukowana 22, AZ1-03) ma znaczną pustą przestrzeń przed rysunkiem 3.2 na następnej stronie. Porównanie z wcześniejszym PDF: strona fizyczna 24 przed rysunkiem wypełniona, więc jest to nowa regresja składu, nie błąd matematyczny. Ponadto krótkie końcowe strony rozdziałów 7 i 9 do oceny przy kosmetycznym odbiorze. Nie deklarujemy końcowego PDF PASS przed rozliczeniem składu. CI PASS, kontrola struktury PDF PASS, odbiór układu otwarty. Kolejna czynność: zlokalizować wymuszenie łamania przed rysunkiem 3.2 i wykonać minimalną korektę, następnie CI/PDF; nie powtarzać audytów matematycznych. AZ1-12 może być rozwijany równolegle. Bez zmian źródeł, centralnych rejestrów i ITER6.
