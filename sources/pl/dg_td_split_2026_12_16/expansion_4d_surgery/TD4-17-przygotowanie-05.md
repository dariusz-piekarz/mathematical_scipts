# TD4-17 — przygotowanie, część 5 (2026-12-18)

- Właściciel: kontynuacja DG/TD, wyłącznie TD4-17.
- Baza ITER6: `a71465c07b460a073aacca048871ddea0e4032ad`; poprzedni blob `d785b1b0b9b1f9d50a254651ccd9fcd1569b89ad`; nowy blob `c3db459effb0e6bb54287a9d7569d4d157316adc`.
- Delta: 1045 wierszy, 14 jednostek, 10 dowodów, 2 sekcje, 1 przykład porównawczy; części 1–4 zachowane.
- Razem: 3854 wiersze, 56 jednostek, 37 dowodów, 10 sekcji, 7 przykładów.
- Kontrole przygotowawcze (nie audyty): 57 różnych etykiet, 108/108 lokalnych ref, 33/33 kwalifikowanych wystąpień ref (30 różnych celów), zgodność środowisk, nawiasów klamrowych w delcie i terminologii; 24/24 zależności zgodne z przypiętymi blobami. Cele TD4-15/16 pozostają tymczasowe do aktywacji.

## Zakres
1. Jednoczesne transformacje regularnych włókien z jawnie określonym obramowaniem i kołnierzami; model TD4-15 zamiast powtarzania podstaw chirurgii torusa.
2. Krotność i klasa zredukowanego torusa, trywialna wiązka normalna, brak ciągłej sekcji w otoczeniu wielokrotnej wartości.
3. Dopełnienie wielu włókien: grupa wolna na k-1 generatorach, zabicie kierunków torusowych, prezentacja po ponownym sklejeniu; dla dwóch włókien cykliczna grupa rzędu NWD krotności.
4. Zachowanie charakterystyki Eulera i sygnatury oraz liczb Bettiego także dla dodatnich krotności bez jednospójności.
5. Dokładna podzielność klasy regularnego włókna przez pq przy względnie pierwszych krotnościach: dodatkowe niezałatane otoczenie, wycinanie i długi ciąg pary, unimodularność.
6. Holomorficzny model przez lokalne okresy, rozgałęzioną zmianę bazy, wolne działanie cykliczne i sklejenie z logarytmem; jawne obliczenie tej samej macierzy brzegowej co w TD4-15.
7. Wzór na wiązkę kanoniczną (lokalny rachunek form różniczkowych i dzielnika zer), K=(npq-p-q)P(f_{p,q}), kwadrat i parzystość formy.
8. Powierzchnie Dolgacheva: rachunek formy, homeomorfizm przez klasyfikację Freedmana, rozróżnienie gładkiego typu jako wynik zewnętrzny. Przykład (2,3) i (2,5) oraz przypadek niewzględnie pierwszych (2,2).

## Zweryfikowane odwołania zewnętrzne
- R. E. Gompf, A. I. Stipsicz, *4-Manifolds and Kirby Calculus*, AMS 1999, §3.3, s. 82–83 (lokalna rodzina, sekcja torsyjna, transformacja holomorficzna), lemat 3.3.4 (warunek jednospójności i parzystości jako porównanie) oraz twierdzenie 3.3.8 (klasyfikacja gładka dla n=1 i względnie pierwszych krotności). Rachunki grupy i klasy włókna wykonano, nie przyjęto ich jedynie z cytatu.
- J. Milnor, J. Stasheff, *Characteristic Classes*, Princeton 1974, rozdział 14, zadanie 14-B (redukcja klas Cherna do klas Stiefela–Whitneya).
- S. Akbulut, *The Dolgachev Surface*, Comment. Math. Helv. 87 (2012), 187–241, §2, arXiv:0805.1524 (przykład E(1)_{2,3}, odniesienie do wyniku Donaldsona).
- Klasyfikacja form oraz Freedman wykorzystane w tym samym zakresie co GW-31; klasyfikacja gładka jest jawnie wejściem zewnętrznym, bez przypisywania samej klasie kanonicznej charakteru dowolnego niezmiennika gładkiego.

Kwalifikowane nowe cele:
- `TD4-15::def:td4-torus-surgery`
- `TD4-15::prop:td4-torus-multiple-fiber`
- `TD4-15::thm:td4-torus-pi1`
- `TD4-15::prop:td4-torus-chi-sigma`
- `TOP-11::thm:euler-thom-16`
- `TOP-11::thm:euler-zeros-16`
- `TD4-15::cor:td4-torus-spin-parity`
- `GW-31::thm:tg-park-homeo`

## Status i wznowienie
**Przygotowanie TD4-17 (części 1–5) zakończone.** Nie jest to odbiór matematyczny ani formalny. Następnie jeden audyt naprawczy całego przygotowanego rozdziału (56 jednostek i 10 sekcji, wraz z tekstem ciągłym), jeden E3/DG-01, jeden S3/R3, odbiór techniczny i przekazanie do centralnej aktywacji TD4. Bez ponawiania poprzednich przygotowań, formalizacji, CI/PDF i resolvera produkcyjnego na tym etapie.
