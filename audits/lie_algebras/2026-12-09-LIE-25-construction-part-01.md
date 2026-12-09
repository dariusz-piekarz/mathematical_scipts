# LIE-25 — tworzenie grupy 1 (09.12.2026)

Właściciel: LIE-owner. Szkic `drafts/pl/lie_algebras/25-algebry-kaca-moodyego.tex`, commit źródłowy 15d1619fb56c2edfaac7b2671816802ce43d4500, blob 7b83c92bc73d702e7a6fe886fdcd567bd71369c0. Odczyt AGENTS.md i standardów, planu lokalnego, raportu przeglądu materiałowego oraz celów zależności grupy 1. Przed zapisem potwierdzono brak szkicu i zgodność planu; po zapisie treść odczytana identyczna z zapisaną.

## Zakres konstrukcji i kontrola R3/S3 przy pisaniu

| Jednostka | R3 | S3 |
|---|---|---|
| Kontekst rozdziału | Jawny zakres n>=1, dowolna macierz uogólniona, bez założenia symetryzowalności | Ciało C, indeksy, typ A i rząd |
| lie:def:cartan-realization | Dwie niezależne rodziny, warunek wymiaru, zgodność izomorfizmu | Typ h, h*, rodziny indeksowane i dziedzina izomorfizmu |
| lie:lem:cartan-realization-dimension | Minimalność przez jądro ograniczenia oraz wymiar anihilatora | Przestrzenie U,L,U*, V*, mapa R i macierz A |
| lie:thm:cartan-realization-exists | Uzupełnienie wierszy do pełnego rzędu, niezależność obu rodzin, osobno k=0 | Rozmiary macierzy, współrzędne funkcjonałów, jawny wzór |
| lie:thm:cartan-realization-unique | Surjektywność map ewaluacji, wspólny obraz, uzupełnienia i izomorfizm bazowy; k=0 | Dziedziny i przeciwdziedziny, A transponowana w mapie ewaluacji, zgodność funkcjonałów |
| Uwaga po jednoznaczności | Rozróżnienie istnienia izomorfizmu i jego jednoznaczności; osobliwy przypadek | Rozpiętość h_i nie jest całym h przy r<n |
| lie:def:kac-moody-root-lattice i tekst po definicji | Jednoznaczność współczynników, izomorfizm Z^n z Q, monoid i dobrze określona wysokość | Q jako podgrupa h*, Q_+ jako podzbiór, ht:Q→Z |

Jest to kontrola przy tworzeniu, nie odrębna stabilizacja ani formalna DK-01. Trzy dowody, dwie definicje, 7 etykiet (w tym rozdział i sekcja), 319 wierszy. Mapa etykiet i wierszy: lie:ch:kac-moody — 3; lie:sec:cartan-realization — 30; lie:def:cartan-realization — 33; lie:lem:cartan-realization-dimension — 67; lie:thm:cartan-realization-exists — 117; lie:thm:cartan-realization-unique — 174; lie:def:kac-moody-root-lattice — 282.

## Kontrola techniczna zakresowa

Stos środowisk begin/end zgodny, etykiety unikatowe w szkicu, 4/4 różnych celów ref istnieją w szkicu lub w odczytanym LIE-01 (blob 00d7ba943406312085218c36b25ec1664bbd7e42, aa:def:generalized-cartan). Zachowano konwencję a_ij=alpha_j(h_i). Nie dodano przykładów ani nie powielono definicji uogólnionej macierzy Cartana. Pełny resolver i skan archiwów pozostają otwarte. Brak lokalnego checkoutu i wykonania narzędzi pilotażu P2; kontrola ręczna i prosta kontrola struktury tekstu, nie pełne CLI ani CI. Bez aktywacji, formalnych E3/DG-01/DK-01, zmian rejestrów produkcyjnych, manifestów lub CI/PDF.

## Punkt wznowienia

1/5 grup napisanych w LIE-25; pokrycie ukończonego materiału 24/27, odebranego matematycznie 24/27 według planu. Następnie grupa 2 — algebra wstępna, rozkład trójkątny, zanurzenie h oraz wolne części dodatnia i ujemna, z kontrolą zależności LIE-07 i LIE-24. Integracja LIE-18–24 odrębnie.
