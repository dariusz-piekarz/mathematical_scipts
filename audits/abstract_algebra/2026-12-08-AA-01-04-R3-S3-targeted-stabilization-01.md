# AA-01–04 — pierwszy odczyt naprawczo-stabilizacyjny po zastosowaniu R3/S3 (08.12.2026)

Właściciel AA-DK01-R3S3-2026-12-08. Przypięty stan wejściowy 44a8325065dd67480d7dc83308131caf61981e76. Odczyt zmienionych sformułowań, przykładów oraz dowodów związanych z 22 zgłoszeniami. Nie jest to pełny nowy odbiór wszystkich jednostek rozdziałów. Odczyt wykazał potrzebę korekt, więc w dotkniętych jednostkach nie zalicza się go jako czystej stabilizacji. Rozróżnienie: P = w tym odczycie nie wykryto nowego defektu w zakresie danego zgłoszenia; K = korekta w tej iteracji, ponowny czysty odczyt konieczny. P nie jest formalnym DK-01 ani dowodem pełnej tożsamości semantycznej wszystkich zależności.

## Odczyt wejściowy — wyniki per zgłoszenie

| ID | Wiersze w blobie wejściowym | R3 | S3 | Wynik i uzasadnienie |
|---|---|---|---|---|
| AA01-S01 | 14–18 | P | P | Zbiory X,Y,Z i typy f,g oraz złożenia określone, poprawna kolejność. |
| AA01-S02 | 29–51 | P | P | Przykład nie używa przedwcześnie pojęcia grupy; jednoelementowy X omówiony, składanie zamknięte, stała nieodwracalna przy co najmniej dwóch punktach. |
| AA01-S03 | 70–104 | P | P | Oba równania mają rozwiązania w G dla ustalonych a,b; istnienie i jednoznaczność z łączności i skracalności. |
| AA01-S04 | 183–191,269–334 | P | K | Definicja transpozycji i zakres sąsiednich indeksów poprawne; doprecyzowano n jako liczbę całkowitą w definicji S_n. Argument o znaku obejmuje pusty iloczyn dla identyczności. |
| AA01-S05 | 411–475 | P | P | Ustalono grupę izometrii, środek, wybrany wierzchołek i regułę redukcji indeksów; relacje, postacie normalne i rozróżnienie ośmiu symetrii mają uzasadnienie. |
| AA01-S06 | 565–601 | P | P | Rząd nieskończony oznacza przeliczalną liczność; różność wszystkich potęg w tym przypadku wykazana. Konwencja działa z przypadkiem rzędu jeden. |
| AA01-RS07 | 572–640 | P | K | Dodawanie klas i izomorfizm poprawne, lecz definicję klas należało uniezależnić od rzędu konkretnego generatora. Kongruencja była też użyta przed ustaleniem znaczenia. Przeniesiono definicję i uzasadnienie do tekstu przed lematem o najmniejszej potędze, bez zmiany etykiet. |
| AA02-01 | 224–286 | P | K | Mnożenie klas dobrze określone, Bézout daje zamknięcie i odwrotność. Uzupełniono rozdzielność potrzebną AA-04 oraz jawny wybór dowolnej jednostki w dowodzie odwrotności; zmieniono odsyłacz do nowego miejsca konstrukcji addytywnej. |
| AA02-02 | 377–385 | P | P | m,a całkowite, m≥2; przykład pseudopierwszości nie wymaga dodatkowego założenia. |
| AA02-03 | 448–460 | P | P | K ciało, n dodatnie całkowite, K× grupa multiplikatywna; jądro i obraz wyznacznika opisane. |
| AA02-04 | 673–699 | P | P | HN podgrupa, N normalna, jądro f=H∩N; naturalna mapa na warstwach jawna i zgodna z dowodem. |
| AA02-05 | 780–787 | P | P | x,y∈G, komutator i generowana podgrupa jednoznaczne. |
| AA02-06 | 195–209 | P | P | d dodatnie całkowite, G grupa, g∈G; odróżnienie elementu rzędu d i podgrupy rzędu d. |
| AA03-01 | 90–126 | P | P | u≠v, addytywna grupa klas, parzystość niezależna od reprezentanta; lokalna rho ma poprawny typ i jądro. |
| AA03-02 | 13–24,129–136 | P | P | Notacja działania wprowadzona przed orbitami; definicja i typ działania zgodne. |
| AA03-03 | 399–413 | P | P | Sprzężenia są automorfizmami, iloraz przez jądro daje poprawną mapę, g,x∈G. |
| AA03-04 | 501–515 | P | P | G₁,G₂ jawne, k dodatnie całkowite, zapis addytywny i zera obu grup poprawne; zachowanie rzędu wynika z iniektywności. |
| AA04-01 | 180–220 | P | K | Hipotezy p,a,m poprawione; dowód wymaga lokalnego określenia formalnych wielomianów przed AA-11. Ustalono skończone sumy formalne i działania współczynnikowe oraz pełny rachunek Bézouta dla dwumianu. |
| AA04-02 | 131–152 | P | K | X_p jawnie ustalone; dopisano wspólny typ przesunięcia T_p, zachowanie sumy oraz T_p^p=id, od którego zależą orbity. |
| AA04-03 | 485–531 | P | P | Działanie na podziałach jest dobrze określone; stabilizatory i ich rozróżnienie są zgodne z poprzednim rachunkiem. |
| AA04-04 | 621–662 | P | K | Konstrukcja afiniczna poprawna z działaniami na klasach; dostosowano odsyłacz i uzupełniono rozdzielność w zależnym AA-02. Nie powtarzano 441 złożeń z raportu projektu. |
| AA04-05 | 664–700 | P | P | Definicja grupy prostej przed twierdzeniem, odsyłacz do kanonicznej AA-05, dowód zlicza rozłączne zbiory elementów rzędów 3 i 5. |

16/22 zgłoszeń bez nowej korekty w zakresie odczytu, 6/22 dotkniętych dodatkowymi korektami lub zmianą zależności. Nie utożsamiać tego z liczbą semantycznych jednostek ani z 16 formalnymi zamknięciami. Wymaga uzgodnienia niezmienionych kontekstów i pełnego pokrycia teorii 2+1, przykładów 1+1. W szczególności AA-03 ma niezmieniony blob, ale korzysta z nowej organizacji konstrukcji klas w AA-01; potwierdzić zachowanie znaczenia tej zależności przy odbiorze. Brak nowej usterki prawdziwości twierdzenia R3; konieczne poprawki kompletności S3.

## Korekty rzeczywiście zapisane

| Rozdział | Blob wejściowy | Blob końcowy | Commit | Kotwice |
|---|---|---|---|---:|
| AA-01 | 9adeb574fe22e4fb2376ed82f295bfac1e63d502 | 21bcc5baacf3af094ee75e096a953b20a2dea58a | f67dd464cd46291a2b0bd530898ea0ad220ac5eb | 4 |
| AA-02 | 22704d0d9f4b20265708262673220ae9ec73509f | 50cb4f453721f588503084c72d64950b993125f8 | dd9f4f47ebbfb1bae1c58069584b44238b493674 | 3 |
| AA-03 | 11b4178f0c6a9959a97d7f23799c1a45c0f58a95 | bez zmian | — | 0 |
| AA-04 | 2ea7bcab69bdc5c1c82bd0f2c69b70824f9799d2 | bebfe7c0369f575e42a8debdc364ed403b4d573a | 7b5f3fb68e49e41031f06c6ff2b1b0c9dab0875b | 4 |

Odczyt zwrotny 3/3 nowych zapisów dokładnie zgodny. Przypięty stan kontroli statycznej 7b5f3fb68e49e41031f06c6ff2b1b0c9dab0875b: wszystkie 4 bloby zgodne, 96/96 etykiet i sekwencje środowisk zachowane. Cztery nowe cele ref z tej iteracji istnieją w sprawdzonych AA-01–05,09,11: aa:lem:rzad-cykliczny, aa:def:pierscien, aa:def:poly-ring, aa:lem:poly-ring-axioms. Wczesny rachunek formalnych wielomianów stanowi lokalne minimum niezbędne do dowodu AA-04, bez przeniesienia kanonicznych definicji i pełnego dowodu AA-11. Nie zweryfikowano pełnej historii archiwalnych właścicieli, nie uruchamiano resolvera aplikacji.

## Zakres odczytu i następny krok

Odczytane zakresy wejściowe: AA-01 14–115,180–205,269–338,409–478,565–646,686–722,738–803; AA-02 191–296,373–391,447–470,670–718,780–799; AA-03 13–59,89–142,399–421,502–525; AA-04 81–131,131–156,180–224,485–536,620–705. Sprawdzono także AA-11 1–60 jako docelowy właściciel konstrukcji wielomianów. Pozostałe konstrukcje wewnątrz dowodów wymagają odrębnego uzupełnienia DK-01, bez ponownego audytu ich poprawności bez przyczyny. Otwarta konwencja pustej półgrupy. Nie zmieniano formalnych rejestrów i manifestów, nie zlecano dodatkowego CI ani nie oglądano PDF. 22/145 zgłoszeń mają zastosowane poprawki; 0/145 formalnie zamkniętych w tej kampanii. Następny krok: czysty odczyt poprawionych jednostek i uzgodnienie zależności na nowych blobach, dalej druga stabilizacja i sceptyczny odbiór tylko wymaganego zakresu, oraz uzupełnienie nieprzejrzanych konstrukcji DK-01.
