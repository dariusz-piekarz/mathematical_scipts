# AT-34 — pierwsze odczytanie stabilizacyjne sekcji 7

Właściciel AT-34; gałąź at-34-draft-staging. Wejście c1ad80c00dd28e8b8362f73caf33d624575151a9, blob be6ad8b2a893ecaf196c5759f9661eb9b4793a93; przygotowany blob c596285462458c970379d784350ea4f425cd128e. ITER6 odczytany na 7b5f3fb68e49e41031f06c6ff2b1b0c9dab0875b, drzewo kompletne; nie ma równoległego AT-34 w sprawdzonych ścieżkach. AT-12, AT-13, AT-33, KAT-23 i KAT-24 zachowują wcześniej odnotowane bloby; odczytano dodatkowo właściwe wyniki AT-04, AT-06, KAT-23 i KAT-24. Aktualny standard R3/S3 odczytany z docs/pl/AUDYT_KOMPLETNOSCI_DEFINICJI.md (329d00592860053eb14f36216587bfab39434ab5); nie tworzono konkurencyjnego rejestru.

## Sekcja 7: jednostki według etykiet

| Jednostka | R3 w odczycie wejściowym | S3 w odczycie wejściowym | Wynik i uzasadnienie |
|---|---|---|---|
| Wstęp sekcji | PASS | PASS | Zakres porównania jest jawny; zapowiedź nie jest używana jako przesłanka dowodu. |
| def:at-group-local-system | PASS | defekt | Wskazano R-moduł i hipotezy twierdzenia o nakryciu uniwersalnym. Działanie przez poprzedzanie pętlą jest lewe; wolność i tranzytywność na włóknie, iloraz diagonalny, lokalne trywializacje i transport są poprawne. Zmieniona jednostka wymaga czystego odczytu. |
| rem:at-group-local-monodromy | PASS | PASS | Transport to g^{-1}, zgodny z odwrotną monodromią prawego działania AT-13. Wybór podniesienia w modelu bar jest wierzchołkiem 1_G. Niezmieniona. |
| def:at-group-local-chains | PASS | defekt | Jawnie wskazano dziedziczony kontekst X,x_0,G,R,M. Pierwsza ściana wymaga transportu w przód w homologii i wstecz w kohomologii. Stopnie 0 i ujemne właściwe. Zmieniona. |
| thm:at-group-local-complex | PASS | PASS | Uzupełniono uzasadnienie i odsyłacz do kryterium podnoszenia sympleksów, także w stopniu 0. Relacja tensorowa z g^{-1} i ekwiwariantność Hom są zgodne z ilorazem diagonalnym. Izomorfizmy w stopniach i zgodność z różniczkami sprawdzone symbolicznie. Zmieniona. |
| thm:at-group-bg-comparison | PASS | defekt | Brak jawnego x_0 i określenia systemu lokalnego w sformułowaniu. Dodano te dane, R, zakres n i odsyłacz do porównania rezolucji. Wolność i dokładność wynikają z poprzedniego dowodu i ściągalności; KAT-24 dopuszcza rozwiązywanie pierwszej zmiennej Tor. Zmieniona. |
| rem:at-group-acyclic-cover | PASS | PASS | Wzmocniono uzasadnienie: homologiczne kryterium Whiteheada stosuje się do mapy z jednospójnego acyklicznego kompleksu CW do punktu; H_0 też jest izomorfizmem. Struktura CW podnosi się na nakrycie. Zmieniona. |
| prop:at-group-bg-cup | PASS | defekt | Jawne G,R,p,q, typy obu iloczynów, identyfikacja grupy podstawowej, zakres x i d. Wzór na włóknach nie zależy od reprezentanta, transport zachowuje parowanie. Rozwinięcie Leibniza ma dwa znoszące się wyrazy o znakach (-1)^{p+1} i (-1)^p; obejmuje p=0 lub q=0. Charakterystyczne sympleksy, również zdegenerowane, tworzą augmentowaną mapę rezolucji; porównanie KAT-23 jest homotopijną równoważnością. Przednia i tylna ściana dają właściwe działanie g_1...g_p na drugim czynniku. Zmieniona. |
| rem:at-group-discrete | PASS | PASS | Rozdzielono grupę dyskretną od topologicznej i jej kohomologii ciągłej. Niezmieniona. |

Łącznie: osiem jednostek etykietowanych oraz wstęp; sześć jednostek zmienionych, trzy niezmienione. 11 lokalnych podmian. Nie stwierdzono fałszywego twierdzenia; braki S3 i uzasadnień usunięto w przygotowanej wersji. Odczyt naprawczy nie jest czystym odczytem stabilizacyjnym zmienionych jednostek. Nie nadano im PASS pierwszej stabilizacji.

## Uzgodnienie wpływu U12 i U39

U12 (rem:at-group-bg): porównanie przez singularny kompleks uniwersalnego nakrycia nie korzysta ze skończoności CW; moduł trywialny jest przypadkiem szczególnym. Znormalizowana rezolucja i nieznormalizowana rezolucja obliczają te same Tor/Ext przez wcześniejsze porównanie. Odsyłacz jest logicznie w przód, ale dowód w sekcji 7 nie opiera się na twierdzeniu U12 o porównaniu. U39 (rem:at-group-lhs-serre): odsyłacz do sekcji 7 jest tematyczny, a słaba równoważność BN -> F i algebraiczny LHS nie korzystają z identyfikacji ciągów spektralnych. Brak nowej zależności dowodowej, brak potrzeby ponawiania sekcji 2 i 6. Ostateczne zamknięcie zależności U12 po czystym odbiorze poprawionych jednostek sekcji 7.

Kontrola statyczna w JS: sekcje 1–6 zachowane znakowo; sekwencje wszystkich 51 etykiet i środowisk identyczne; dwa nowe różne cele odsyłaczy (thm:kryterium-podnoszenia i cor:whitehead-homologiczny) potwierdzono w AT-04 i AT-06. KAT-23::cat:thm:resolution-comparison odczytany i zgodny z zastosowaniem. Bez uruchomienia lokalnych walidatorów/CI/PDF; kontrola symboliczna nie jest formalizacją Lean. Bez integracji i statusów DK-01, E3, DG-01.

Następnie: ukierunkowany czysty odczyt sześciu zmienionych jednostek sekcji 7 na nowym blobie, zamknięcie zależności U12 i pierwszej stabilizacji całego rozdziału. U21 i U29 nadal w odrębnej ścieżce 1+1.
