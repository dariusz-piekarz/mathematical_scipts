# AZ1-11 — przegląd materiałowy

Pozycja drukowana 9, stabilny ID AZ1-11, tytuł Granice funkcji holomorficznych. Wyłącznie szkic drafts/pl/complex_analysis_i/11-granice-funkcji-holomorficznych.tex oraz lokalny plan i raporty. AZ1-07 pozostaje po AZ1-11.

## Źródła i właściciele
- Błocki, Funkcje analityczne (2007), tw. 6.4, s. 16: granica holomorficzna i zbieżność wszystkich pochodnych. Tw. 6.5 (Montel) pozostaje w AZ1-27. Tw. 14.4 i wn. 14.5, s. 41: pełna stabilność liczby zer po Rouchém w AZ1-17; wcześniej wersja o niezerowaniu i granicy funkcji różnowartościowych.
- ITER6 4c09dbde797667362c9c1db846d6a26a0df83824: AM1-18 d7729f36ef223841b960698843b81bd1262d8693 (ma1:def:local-compact-uniform, ma1:thm:local-compact-uniform, ma1:thm:weierstrass-test); AM2-09 5c09e6586f1e1605ae13db8211df7a9ab4629a08 (ma2:def:normal-series); bez powtarzania ogólnej teorii zbieżności.
- AM1-33 34cf004e79f95367e2dede975ae88e464025457a i AM2-32 07af47da4b4b335537959cc34751f5794e7e550d: ogólna teoria całek z parametrami; AZ1-11 specjalizacja do parametru zespolonego, wykorzystanie lokalnego wzoru Cauchy'ego lub Morery.
- AZ1-08 ef92fab91e4c586a2c6f4d2b47a7015d13536905: az1:thm:cauchy-integral-disk, az1:thm:cauchy-kernel-derivative, az1:thm:cauchy-higher-derivatives, az1:thm:cauchy-estimates, az1:thm:morera. AZ1-09 f19902d8567bb532817c8e7b965e4466107565d5: az1:cor:isolated-zeros, az1:thm:identity-principle. AZ1-10 b506b344ca33b8b432a6d1a23c233954abb1695f: az1:thm:minimum-modulus, az1:cor:maximum-modulus-boundary.
- Wyszukiwanie tekstowe trzech fraz na domyślnej gałęzi nie zwróciło trafień; to nie jest pełna kontrola archiwów ani dowód braku duplikatów. Pełny skan pozostaje otwarty.

## Zakres czterech sekcji
1. Zbieżność lokalnie jednostajna, na zwartych, półnormy na niepustych zwartych podzbiorach otwartego U, zbieżność punktowa i jednostajna jako przypomnienie AM1-18. Rozróżnienie ciągu i rodziny; bez teorii rodzin normalnych.
2. Twierdzenie Weierstrassa z lokalnego wzoru Cauchy'ego oraz holomorficzności całki z jądrem; oszacowania pochodnych na mniejszym kole z prawidłowym promieniem; zbieżność wszystkich pochodnych na zwartych przez skończone pokrycie. Szeregi funkcji holomorficznych i różniczkowanie wyraz po wyrazie, kryterium majoranty przez odsyłacz. Nie powtarzać szeregów potęgowych AZ1-09 ani AM2-11.
3. Lokalny Hurwitz: izolowane zero granicy wymusza zero każdego dostatecznie późnego wyrazu w dowolnym odpowiednio małym kole. Dowód bez Rouchégo: dodatnie minimum modułu granicy na brzegu, mała wartość w środku, sprzeczność z zasadą minimum dla funkcji bez zer. Dychotomia na obszarze: granica funkcji niezerujących się identycznie zerowa albo bez zer. Granica funkcji różnowartościowych na obszarze stała albo różnowartościowa (dla ustalonego a zastosować lokalny Hurwitz do f_n(z)-f_n(a) na kole niewchodzącym w a). Pełna stabilność krotności w AZ1-17.
4. Całki Riemanna po ustalonym zwartym przedziale z parametrem zespolonym: wspólna ciągłość, holomorficzność przekrojów, holomorficzność całki przez lokalną jednostajną zbieżność sum Riemanna na zwartych i twierdzenie Weierstrassa; pochodne pod znakiem całki przez wzór Cauchy'ego i oszacowania (jawna kontrola jednostajna na produkcie zwartym). Wersja niewłaściwa pod lokalnie jednostajną kontrolą ogonów; przykłady tylko po rozliczeniu właścicieli.

## Stan
Przegląd wstępny wykonany w powyższym zakresie; tworzenie 0/4, R3/S3, audyt naprawczy, stabilizacje i formalny odbiór otwarte. Bez aktywacji i dodatkowego CI. Pełna kontrola archiwów oraz resolvera pozostaje otwarta.
