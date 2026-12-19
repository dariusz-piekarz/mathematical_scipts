# DT-13–15 — uzgodnienie E3 i DG-01 (2026-12-04)

Zgodność aktualnych źródeł i bezpośrednich zależności z raportami distribution_theory_ch13/14/15_detail_2026-12-04.md potwierdzono porównaniem drzewa gałęzi. Nie powtarzano zaliczonej procedury 2+1 ani odrębnego E3.

| DT | Blob | Jawne przykłady | Zależności zgodne | CI potwierdzone | Historyczny PDF |
|---|---|---:|---|---|---|
| 13 | 7092d1704dd1f3a003209958a94bea9822790854 | 1 | DT-01/03/07/09/10/11 | 47311246443 | 112–117 |
| 14 | 250db145b9d1d01629f6213cbd60ef4b2e9ce88a | 1 | DT-01/07/09/10/11/12, ME-16/21 | 47314232113 | 118–122 |
| 15 | 08bcdd95072e05301a79e0c3056bb2846f0146bd | 2 | DT-09/11/14, GMT-03/05 | 47317504426 | 123–129 |

Odczytano wszystkie cztery jawne przykłady, uwagi i wybrane wywody przykładowe w dowodach:
- DT-13: iloraz norm Gaussa, potęga 2π, krańce p=1,2 i rozróżnienie dolnego oszacowania od ostrej stałej Babenki–Becknera. Kontrprzykład dla p>2: rozłączne nośniki, moment parzysty sumy losowych znaków, liczba wzorców i dodatni wykładnik 1/q−1/2; dla p=∞ rekurencja Rudina–Shapiro i stosunek N do sqrt(N).
- DT-14: transformata Diraca, norma i brak zanikania, skończona kombinacja atomów, w tym pokrywające się punkty. Kontrprzykład wyboru reprezentantki przy splocie z deltą; rozkład polarny miary i wariacja produktu; równość normy operatora dla miary dodatniej przez wartość w zerze i ciągłość.
- DT-15: wzór na transformatę kuli, potęgi R i ρ, wyraz brzegowy i wartość w zerze; wymiary 2 i 3, szereg Bessela i całkowanie przez części. Osobliwa miara sferyczna z transformatą w C0, także dla d=2; zmiana wagi w transformacji Hankela i unitarność. Bez koniecznych korekt.

Liczby etykiet / zwykłych / kwalifikowanych odsyłaczy zgodne z historycznymi raportami: 9/21/0, 9/22/8, 10/19/4. Nie wykonano nowego pełnego testu resolvera. Historyczne bramki standardów 47311246325, 47314232029, 47317504327 oraz trzy CI rozdziałów potwierdzono ponownym odczytem wyników Actions. Wszystkie success. Zachowano wcześniejsze oględziny PDF na właściwych blobach, nie oglądano nowego PDF.

Porównanie drzew z commitami odbiorowymi c3bbc97ce1006b8eed440b9e7bbf07a791a5b542, d2912874da11a198acef44797837cb8e9c4decfb, f77f97937482ae3ddcc1b93124fd5534223c1606 wykazało zmianę wcześniejszych DT-02 i DT-06 (udokumentowane korekty terminologiczne w raportach tej kampanii), mastera DT i późniejszych rozdziałów. Master zmienił atlasref: lokalne cele DT otrzymują hyperref, odsyłacze międzytomowe zachowują tekst. Nie stwierdzono zmiany bezpośrednich zależności matematycznych DT-13–15. Nie ma podstaw do zerowania odbiorów E3/DG-01; aktualny pełny CI i PDF całej książki pozostają do potwierdzenia po integracji. Brak zmian TeX i nowych przykładów. Następna partia DT-16–18.
