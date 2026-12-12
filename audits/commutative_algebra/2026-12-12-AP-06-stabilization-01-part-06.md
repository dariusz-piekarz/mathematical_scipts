# AP-06 — domknięcie pierwszej stabilizacji, partia 6

AP-owner; wyłącznie nieaktywny szkic. Punkt wznowienia d695ccc484d929605ca77a21fa25c66be0fada2f, AGENTS c986033eb86f74a4a31aa0442d92f5ed8ac9d6d1, plan 6c713ede5db0fbe207a819953360ecad95b346a8. Odczyt sekcji 7–10, wiersze 674–1358 końcowego źródła. Wejście 334d93a86b97f8b49c2a0c1fc069d4bca7cc438e; poprawki a9d47ae4c6580871e1cd44939b718dabc2013341 i d509615df8972f33000197b0b71b6071d8c13706; wyjście a11cc8e9980e8f3ed2e63b0873dfb8f77647e850. Sekcje 1–6 znakowo niezmienione względem partii 5.

| Jednostka | R3 | S3 | Rozliczenie |
|---|---|---|---|
| Kontekst kompleksów, kohomologii i Tor | PASS | PASS | Typy, stopnie, d^2=0, tensor i kohomologia |
| ga:lem:family-flat-complex | PASS | PASS | Lokalna rewalidacja poprzednich zmian: n=0 i q=n, naturalna mapa, zakres n i typ iniekcji; zachowany historyczny argument |
| Kontekst pierścienia lokalnego artinowskiego | PASS | PASS | Niezerowość, nilpotentność jedynego ideału maksymalnego, ciało reszt |
| ap:thm:flat-artin-local-free | PASS | PASS | Pierwszy czysty odczyt: dowolna baza ilorazu, surjekcja przez nilpotentność, Tor, zanik jądra bez skończonego generowania |
| Kontekst R_1 i R_n | PASS | PASS po korekcie | Struktury nad k, izomorfizm dla n=1, zakres całkowitego j>=0 |
| ga:thm:family-dual-flat | PASS | PASS | Dowód identyczny znakowo z ALG-18; sprawdzono nowy kontekst, zachowano odbiór |
| ga:thm:family-higher-flat | PASS lokalnie | PASS lokalnie po korekcie | Jawna niezerowa rodzina współczynników i wybór b_i przez przesunięcie potęg; skończony nośnik, niezerowy wyraz stały i sprzeczność po redukcji. Bez ponawiania historycznego odbioru |
| Kontekst prezentacji i rzutowości | PASS | PASS | Zgodne definicje AP-05, AA-16 |
| ap:lem:fp-finite-kernel | PASS po odczycie | PASS po korekcie | Jawne podniesienia obrazów baz przez p i q; im(Ad)+im(id-AB)=ker p, skończone generowanie, ranga 0 |
| ap:thm:fp-flat-local-free | PASS | PASS | Pierwszy czysty odczyt: dwukrotna Nakayama na skończenie generowanych modułach, Tor i naturalny izomorfizm z ilorazem, ranga 0 |
| ap:lem:fp-hom-localization | PASS po korekcie i odczycie | PASS | Bez powołania na niezweryfikowaną własność uniwersalną modułów: zgodność reprezentantów f/s, liniowość, identyfikacja jądra przez prezentację i dokładność lokalizacji |
| Kontekst Spec i lokalnej wolności | PASS | PASS | D(s), definicja lokalna, ranga zależna od punktu |
| ap:thm:fp-flat-projective | PASS po odczycie | PASS po korekcie | R=0, lokalizacja prezentacji, zejście izomorfizmów z R_p do R_s, skończone pokrycie, zejście skończonego generowania M i ker q, globalne rozszczepienie przez lokalizację Hom, prezentacja składnika sumy prostej; jawne rangi i zakresy indeksów |

Nowe dowody w tej partii: 5 (dwa czyste odczyty bez zmian, trzy z koniecznym doprecyzowaniem). Po zapisie a9d47ae4 odczytano ponownie pełną sekcję 10: podniesienia A,B są dobrze określone z wolności, rachunek obrazów się nie zmienia; dla Hom równoważność ułamków implikuje równość po odwróceniu u,s,t, dodawanie i mnożenie są zgodne, dalsze utożsamienie jąder używa skończonej prezentacji i dokładności; w zejściu lokalnej wolności zakres i oraz j jest skończony, zatem liczników i generatorów jądra jest skończenie wiele. Pozostałe implikacje sprawdzone w tym odczycie bez nowej usterki. Jest to pierwszy czysty odczyt po zmianie tych trzech dowodów, a nie drugi. Końcowa zmiana d509615d dotyczy tylko sekcji 9; ponowny odczyt zmienionego fragmentu potwierdza skończony nośnik rodziny b_i i zachowanie sprzeczności także przy ell=n. Nie resetuje odbioru nowych jednostek.

## Rozliczenie historyczne

ALG-18 974c9e0b9f9134f498789319f0b907cd36e4335d, zgodny z rejestrem M 6d45da09a29b39c520572368635d3db0aaca6cdc (verified, 34/34 dowodów, 13/13 przykładów) i E fbaaf862d273ad8f85849224d85ca682cc64687f (E3). Dowód ga:lem:family-flat-complex różni się wyłącznie udokumentowanym doprecyzowaniem przypadków brzegowych i typów; indukcja i zastosowania Tor bez zmian. Dowód ga:thm:family-dual-flat identyczny znakowo. Dowód ga:thm:family-higher-flat przed tą partią identyczny znakowo; doprecyzowano istniejący wybór b_i, bez nowych założeń. Rewalidacja lokalna zamiast ponownego 2+1. Z poprzedniej partii zachowany odbiór ga:thm:family-pid-flat. Nie zmieniano aktywnego ALG-18 ani jego statusu. Argument z ALG-22 wydzielony i rozszerzony do dowolnego modułu jest w AP-06 nową jednostką i przechodzi 2+1.

## Bilans i zależności

10/10 sekcji, 18/18 dowodów rozliczonych: 14 nowych lub adaptowanych dowodów po pierwszym czystym odczycie oraz 4 historyczne z zachowanymi odbiorami i właściwą rewalidacją. Definicja wiernej płaskości i konteksty również objęte odczytem. Żadnego nowego przykładu. Druga stabilizacja obejmie wyłącznie 14 nowych/adaptowanych dowodów i związane jednostki, bez powtarzania odebranych 4 dowodów ALG-18.

Ponownie sprawdzone bloby zależności w sekcjach 7–10: AP-04 2b155a23e66525c6cdf9781efb5522801e7d97f2, AP-05 9b05af4047daade14e3c5a890155e852d4085e8a, AA-16 a814f9d6e56f33f7d7f580702c134fde3919cf07, KAT-24 9cde627131db132316eaf3b358343638bbdfbed8, ALG-22 eadcf2bc22b3cd529554f3e3d3ebe99c9d060a31, AP-02 8e3db6109456cea2e30f50360be24672cff09d8e, AA-18 e7569717f17b0b5c40307406b5f783a444989aa4, AP-01 e3d64f8e2fcc48ece1747bbde75e5d6351a7048c; wszystkie zgodne z 04. Hipotezy Nakayamy i zanikania Tor sprawdzone, zgodne definicje lokalnego pierścienia, spektrum, prezentacji i rzutowości. AP-05 nadal nieaktywny; odbiór zależności KAT i ALG nie jest awansowany przez AP.

1358 wierszy, 20 unikatowych etykiet, 26/26 lokalnych ref, 39 wystąpień atlasref do tych samych 28 fizycznych celów co w raporcie 04, poprawne zagnieżdżenie środowisk. Nie wykonano CI/PDF/produkcyjnego resolvera, pełnego skanu importerów, nie nadano formalnych statusów ani nie zmieniono aktywnych źródeł. Następnie AP-06 — druga stabilizacja nowych i adaptowanych jednostek (14 dowodów), bez ponawiania historycznych odbiorów.
