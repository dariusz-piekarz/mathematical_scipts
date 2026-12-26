# DG-01 — standard szczegółowości tekstu matematycznego

WZORZEC: źródłowy rozdział 01 geometrii i topologii różniczkowej, plik
[DG-01](../../chapters/pl/differential_geometry_and_topology/01-rozmaitosci-rozniczkowe.tex) (kanoniczne źródło Biblioteki matematycznej). Po przejrzeniu źródła
zidentyfikowano strukturalny standard: motywacja, każda definicja z jawnymi
obiektami i kwantyfikatorami, rozbicie warunków, przykład/kontrprzykład,
dowód w pełnych krokach, komentarz interpretacyjny, rysunek tam gdzie pomaga.

## Reguła obowiązkowa dla kolejnych iteracji we wszystkich skryptach

1. Zanim użyjesz pojęcia, wyjaśnij problem motywujący i podaj ścisłą definicję.
   Każdy symbol niestandardowy lub wieloznaczny zdefiniuj **przed pierwszym
   użyciem**, także w twierdzeniu, dowodzie, przykładzie i podpisie rysunku.
   Podaj argumenty, wynik i regułę działania operacji; sama jej nazwa nie
   wystarcza. Jeśli definicja istnieje wcześniej, podaj jawny odsyłacz przed
   użyciem i przypomnij znaczenie w niejednoznacznym kontekście. Uwzględnij
   zakres zmiennych i różnicę między obiektami języka a metajęzyka. Przy skomplikowanym wzorze
   rozpisz go na słowa i wyjaśnij kierunek kwantyfikatorów.
2. Każdy nietrywialny dowód rozbij na uzasadnione kroki; nazwij konstrukcję,
   wykaż jej istnienie i dobrze określoność, podaj zakres użytych aksjomatów,
   przeprowadź oba kierunki równoważności osobno. Nie zastępuj dowodów
   zdaniami „oczywiste”, „analogicznie” ani „standardowo” przy istotnych etapach.
3. W uzgodnionym zakresie nowego materiału po definicji lub nowym twierdzeniu przewiduj obliczalny ręcznie przykład
   z wyjaśnieniem każdej czynności i przykład graniczny/kontrprzykład tam,
   gdzie ujawnia on konieczność założeń. Dodanie nowego przykładu wymaga zgody użytkownika zgodnie z AGENTS.md; w audycie istniejącego materiału zgłoś brak jako propozycję.
4. Odniesienia do wcześniejszych rozdziałów tylko przez poprawne odsyłacze;
   pojęcia jeszcze niewprowadzone trzeba najpierw zdefiniować lub wyraźnie
   odłożyć na później, nie używając ich w dowodzie.
5. Jeśli rysunek pomaga, dodaj go wewnątrz źródła (TikZ), sprawdź podpis
   i brak kolizji po kompilacji. Nie wstawiaj nieistniejących zależności.
6. Audyt obejmuje również poprzednio napisane rozdziały: pisownię,
   poprawność matematyczną, wszystkie kwantyfikatory, ukryte aksjomaty,
   dowody, przykłady, niestandardowe symbole, rysunki i odsyłacze.
7. Format: zwarte składy LaTeX bez pustych stron; nie skracać treści
   celem zaoszczędzenia miejsca. Polski styl: „ciąg”, „ciągowy”, „ciało”,
   „obszar” w znaczeniu open connected domain, `\chi_A` i zestawienie `(f,g)`.
   Zakaz słowa „tensorowanie” oraz jego odmian.

8. **Zachowanie etykiet przy kopiowaniu z Biblioteki:** przenosząc lub kopiując
   fragment, rozdział albo dowód z istniejącego zasobu Biblioteki matematycznej,
   zachowuj bez zmian wszystkie oryginalne deklaracje `\label{...}` oraz
   odpowiadające im odsyłacze (`\ref`, `\eqref`, `\cref` i pokrewne).
   Nie generuj arbitralnie nowych nazw etykiet i nie zastępuj ich przez numery
   rozdziałów. Weryfikuj po skopiowaniu, czy zachowano **dokładnie** zestaw
   etykiet oraz powiązanych odwołań (wraz z wielokrotnością wystąpień),
   i prowadź mapę pochodzenia źródła.
   Jeżeli istnieją kolizje tych samych nazw między niezależnymi skryptami,
   **nie przemianowuj ich po cichu**: odnotuj właścicieli i zakresy,
   zachowaj źródłowe deklaracje, a rozwiązanie zapewnij przez jawnie
   udokumentowane kwalifikowanie celu/aliasy w aplikacji lub zatwierdzony
   etap integracji; nie pozwól, by odsyłacz wskazał przypadkowo cudzy wynik.
   Reguła dotyczy również przyszłych scalanych wersji — różne warianty
   dowodów muszą zachować pochodzenie i działające odsyłacze.

Powyższy standard dotyczy także geometrii, algebry, topologii,
analizy funkcjonalnej, PDE, teorii miary i wszystkich pozostałych
polskojęzycznych tekstów matematycznych.

9. Terminologię sumy zbiorów i innych pojęć określa [globalny standard terminologiczny](../../docs/pl/standardy_terminologiczne.md).

## Obowiązkowa kontrola kompletności DK-01

Przed formalnym DG-01 wymagany jest udokumentowany odczyt kompletności wszystkich definicji, sformułowań wyników, przykładów i wprowadzeń oznaczeń. Każdy obiekt musi mieć określony typ, strukturę macierzystą, zakres kwantyfikacji i założenia; każda operacja — dziedzinę, przeciwdziedzinę, regułę i warunki dobrego określenia. Niejawna przynależność do rozszerzenia ciała, przestrzeni lub innej struktury to defekt blokujący, nawet gdy dowód jest matematycznie poprawny. Nie wolno oczekiwać od czytelnika odtworzenia kontekstu z późniejszego dowodu. Pełne zasady, dowody pokrycia i globalna kampania: [DK-01](../../docs/pl/AUDYT_KOMPLETNOSCI_DEFINICJI.md).

DK-01 wymaga od 08.12.2026 oddzielnego potwierdzenia **R3 (kompletność matematyczna: hipotezy, kompletność definicji, istnienie i dobre określenie konstrukcji, wymagane warunki jednoznaczności)** oraz **S3 (kompletność redakcyjno-semantyczna: typy, struktury macierzyste, kwantyfikatory, indeksy, dziedziny, przeciwdziedziny, notacja i zakres kontekstu)** dla każdej jednostki. Brak któregokolwiek kryterium blokuje DK-01 i nowy DG-01. Stosuj oba przy tworzeniu i oceniaj w jednym wspólnym odczycie S3/R3 po wspólnym E3/DG-01, zgodnie ze skróconą globalną procedurą od 16.12.2026. Szczegółowy kontrakt i reguły dokumentowania zawiera [DK-01](../../docs/pl/AUDYT_KOMPLETNOSCI_DEFINICJI.md). Od 09.12.2026 przy naprawie R3/S3 wcześniej odebranej jednostki wystarcza jeden lokalny odczyt zmienionego sformułowania i odpowiadającego mu dowodu, potwierdzający kompletność i dalszą poprawność. Zachowaj uzyskane DG-01/E3; nie ponawiaj 2+1/1+1 ani niezmienionych jednostek. Uznaj już wykonany czysty odczyt po ostatniej poprawce. Szczegóły i granice wyjątku: AGENTS.md §5.1.

## Procedura nadrzędna

Kolejność rozbudowy, skróconą procedurę audytów, odbiór techniczny i globalny audyt spójności określa [AGENTS.md](../../AGENTS.md), §5–7. Niniejszy dokument określa szczegółowe kryteria i dowody, nie odrębną kolejność pracy.
