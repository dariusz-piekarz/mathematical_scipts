# ALG-13 — pełny audyt 01 (naprawczy), 04.12.2026

Przeczytano wszystkie sześć sekcji kanonicznego źródła chapters/pl/algebraic_geometry/13-snopy-quasi-koherentne-i-koherentne.tex, blob 44ac7483436a703d5ae47484fd490f0f18094269: 15 dowodów, 4 jawne kontrprzykłady, uwaga o wiązkach i rachunki w tekście. Ponownie sprawdzono bloby pięciu zależności wskazanych w [raporcie wznowienia](2026-12-04-ALG-13-detail-resumption.md); wszystkie identyczne. W szczególności sprawdzono pełny argument kryterium izomorfizmu na źdźbłach w dowodzie ga:thm:scheme-reduction.

## Zakres odczytu
1. Lokalizacja i równoważność: dobrze określone homomorfizmy, odwrotności, zgodność ograniczeń, unikanie błędnego koła, przypadek pustych otwartych. W dowodzie lokalizacji zastąpiono „pierwszy niezerowy składnik” jawnymi modułami M_f oraz Gamma(D(f),F), ponieważ mogą być zerowe.
2. Dokładność i koherencja: kryterium na źdźbłach, abelowość QCoh, izomorfizm tensorowo-lokalizacyjny, skończone generowanie przez liczniki, jawne podniesienia w dowodzie skończonej prezentacji, hipoteza noetherowskości, jądra i kojądra. Kontrprzykład nieskończenie wymiarowego modułu nad ciałem: sprawdzone skończone nośniki i brak skończonego generowania.
3. Obraz odwrotny: oba sprzężenia, reprezentanci granic prostych, źdźbła iloczynu tensorowego, dobrze określony izomorfizm lokalizacji, zgodność z ograniczeniem, prawostronna dokładność bez płaskości i pełna dokładność z płaskością; prezentacje i ranga zero.
4. Obraz prosty: redukcja do bazy afinicznej, quasi-zwartość przecięć, skończony opis jądra, zgodność lokalizacji i ograniczeń; kontrprzykład z nieskończonym iloczynem A/(t^n), rozdzieloność diagonalnej, niezerowa klasa po lokalizacji.
5. Projekcja i płaska zmiana bazy: kanoniczne morfizmy, identyfikacja obu stron, skończone sumy, naturalność, płaskość i dokładność, sklejanie, przypadek nierozdzielony i puste źródło. Kontrprzykład D(t) ∪ D(x): rachunek przecięcia lokalizacji, niepłaskość specjalizacji, włókno i brak surjektywności.
6. Snopy lokalnie wolne: bazy i rangi, Hom, kanoniczny izomorfizm i jego odwrotność, sklejanie, uwaga o względnym spektrum (pełna konstrukcja jawnie odłożona). W kroku 3 określono R=O_X(W) dla dowolnego W, nie tylko otwartego w jednej trywializacji. Kontrprzykład pierścienia k⊕V: aksjomaty, jedyny ideał pierwszy, jądro, obraz, nośniki i brak koherencji.

## Wynik
Brak błędnych twierdzeń lub koniecznych rozbudów przykładów. Dwie konieczne drobne korekty precyzji redakcyjnej; żadnych zmian tez, konstrukcji ani etykiet. Commit 2f292f38458afe183fb079b97c10c4435f471386, nowy blob 104fae206491b106ef95928a1fb2da6f3437c015. Sekwencja etykiet i odsyłaczy identyczna; kontrola statyczna po zmianie: 27 etykiet, 45 lokalnych odsyłaczy, środowiska poprawnie zagnieżdżone. Przegląd diagramów na poziomie źródła, bez renderowania.

Odczyt naprawczy, nie zalicza pełnej czystej stabilizacji: 0/3. Wszystkie cztery jawne kontrprzykłady uznano merytorycznie za szczegółowe; nie nadano E3, ponieważ brak aktualnej kontroli CI/PDF i formalnego zapisu odrębnego odbioru przykładów na nowym blobie. Następny krok: pierwszy pełny czysty audyt na nowym źródle. ALG-14 pozostaje poza aktywnym tomem.
