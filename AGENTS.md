# AGENTS.md — globalne zasady pracy nad Biblioteką Matematyczną

Zasady obowiązują wszystkie polskojęzyczne skrypty, plany, audyty, podpisy rysunków oraz migracje. Szczegółowe standardy wskazane poniżej pozostają wiążące. Polityka rozwoju aplikacji oparta na ryzyku pozostaje bez zmian.

## 1. Rozpoczęcie i wznowienie pracy

Przy każdym nowym zadaniu lub wznowieniu (również skrótowym poleceniu kontynuacji) odczytaj aktualny AGENTS.md z gałęzi roboczej oraz:
- [DG-01](application/docs/MATHEMATICAL_WRITING_GRANULARITY_STANDARD.md);
- [standard terminologiczny](docs/pl/standardy_terminologiczne.md) i [standardy CI](docs/pl/CI_STANDARDY_MATEMATYCZNE.md);
- [audyt szczegółowości](docs/pl/AUDYT_SZCZEGOLOWOSCI_GLOBALNY.md) i [audyt przykładów](docs/pl/AUDYT_PRZYKLADOW.md);
- [plan globalny](docs/pl/PLAN_GLOBALNY_BIBLIOTEKI_MATEMATYCZNEJ.md), [inwentaryzację](catalog/global_library_inventory.json), właściwy plan lokalny, aktualne rejestry i standardy szczegółowe odpowiednie dla zadania.

Nie polegaj wyłącznie na pamięci rozmów ani historycznych raportach. Przed zaliczeniem etapu porównaj aktualne bloby źródeł i zależności z dowodami audytu. Brak dostępu oznacza blokadę, nie PASS.

## 2. Koordynacja równoległych prac

- Jeden rozdział — jeden aktywny czat modyfikujący. Przed zapisem odczytaj aktualny plan lokalny, wskazanie właściciela zakresu i blob źródła. Nie rozpoczynaj równoległej rozbudowy tego samego rozdziału; samo polecenie kontynuacji nie uprawnia do przejęcia cudzej partii.
- Jeśli od poprzedniego zapisu inna sesja zmieniła rozdział, zatrzymaj edycję i ustal zakres konfliktu. Nie przechodź automatycznie do kolejnej sekcji, nie dopisuj równoległych dowodów i nie cofaj cudzych commitów. Sesja wyznaczona przez użytkownika do scalenia może uporządkować zastany materiał, zachowując etykiety, dowody i aktualny blob.
- Zapisuj aktywne przydziały i ograniczenia zakresu w planie lokalnym; zwalniaj przydział dopiero przy przekazaniu pracy lub zakończeniu zadania. To reguła koordynacyjna, nie techniczna blokada GitHub. Przed każdym zapisem sprawdź SHA aktualnego pliku; rozbieżność wymaga ponownego odczytu i uzgodnienia, nie wymuszonego nadpisania.

Czat centralny odpowiada za standardy, wspólną infrastrukturę, walidatory i techniczne uzgodnienia Git. Czat właściciela skryptu odpowiada za treść matematyczną, lokalny plan i odbiory. Centralna kontrola zgłasza wykryte defekty właścicielowi zamiast samodzielnie naprawiać materiał lub awansować jego statusy. Techniczne scalenie zachowuje wpisy właścicieli, bez ponawiania zgodnych audytów; przy konflikcie semantycznym przerywa zapis.

### 2.1. Centralne domknięcie produkcyjne (decyzja użytkownika 12.12.2026)

- Właściciel skryptu kończy uzgodniony zakres, lokalne audyty i dostępny odbiór techniczny, zapisuje dokładny commit, bloby źródeł i istotnych zależności, dowody oraz konkretne otwarte bramki wspólne w istniejącym planie/rejestrze. Przekazuje taki zakres do centralnego odbioru i zwalnia przydział merytoryczny; nie uruchamia kolejnych globalnych resolverów wyłącznie dlatego, że zmienił się niezwiązany skrypt lub HEAD.
- Status „merytorycznie zakończony — oczekuje na centralny odbiór produkcyjny” opisuje stan procesu, nie zastępuje formalnego E3/DG-01 ani PASS CI/PDF. Zachowuj uzyskane statusy i ich dowody; nie nadaj brakujących statusów bez wymaganych dowodów. Nie otwieraj ponownie odebranych jednostek ani nie rozszerzaj zakresu dla samego oczekiwania na integrację.
- Centralny koordynator zbiera przekazane zakresy i rozlicza wspólne bramki na jednym przypiętym kandydacie Git (dokładny SHA, nie ruchomy HEAD). W okresie jego odbioru właściciele nie zmieniają wejść tego kandydata; dalsze niezwiązane prace mogą być przygotowywane poza nim. Nie cofaj ani nie nadpisuj równoległych commitów. Przed integracją porównaj rzeczywiste wejścia walidacji kandydata i wersji docelowej.
- Wykorzystaj istniejące ważne dowody. Uruchom jeden wspólny odbiór resolvera/indeksu i odpowiednie wspólne bramki na kandydacie; skompiluj tylko zakresy bez aktualnego dowodu CI/PDF. Zbierz wszystkie defekty w jednym przebiegu, przypisz właścicieli, napraw partiami; ponów tylko niezaliczone lub rzeczywiście dotknięte kontrole. Wymagane automatyczne bramki, ochrona gałęzi i wcześniejszy CI zmian wysokiego ryzyka pozostają bez zmian. Nie oznaczaj nieuruchomionego, anulowanego ani niezgodnego przebiegu jako PASS.
- Po potwierdzeniu wszystkich wymaganych bramek i zgodności wejść zintegruj odebrany zakres, uzgodnij rejestry bez powtarzania audytów i zamknij zadanie. Jeśli pozostaje rzeczywisty defekt lub brak dostępu, zapisz jeden konkretny centralny bloker z dowodem i właścicielem zamiast wielokrotnie kierować skrypt do tego samego globalnego odbioru. Procedura ta ma pierwszeństwo przed rutynowym uruchamianiem wspólnych bramek przez właścicieli; nie obniża kryteriów odbioru z §5–7.

### 2.2. Docelowy zakres bramki integracji (decyzja użytkownika 12.12.2026)

Skrypt i jego rzeczywiste zależności stanowią jednostkę odbioru. Istniejące defekty innych, niezwiązanych skryptów pozostają w ich kolejce, nie stanowią same przez się blokady scalenia. Nowe regresje gdziekolwiek, rzeczywiste konflikty Git, błędy zakresu lub istotnych zależności oraz nieustalony wpływ zmian infrastruktury blokują odbiór. Zachowuj obowiązkowe dowody E3/DG-01, CI/PDF i historię. Ważność dowodu wynika z zgodności konkretnych wejść i wersji kontroli, nie z tożsamości całego HEAD. Akceptacje leksykalne wiąż z rzeczywiście sprawdzonym kontekstem; zmiana poza nim nie wymaga nowej oceny. Nie zastępuj rzeczywistego odsyłacza samą nazwą etykiety: wspólna nazwa w rozłącznych przestrzeniach skryptów nie jest kolizją, o ile cele są jednoznaczne. Globalny stan biblioteki i bramka regresji pozostają osobnymi wynikami.

Realizacja: [CI zakresowe](docs/pl/CI_ZAKRESOWE_SCALANIE.md). Do czasu technicznego odbioru nowego routingu zachowaj aktualną ochronę gałęzi; pilotaż nie jest automatycznym PASS ani zgodą na pominięcie bramki. Po wdrożeniu zasada zakresowa zastępuje wymóg naprawiania niezwiązanych defektów globalnych z §2.1, a nie wymagania odbioru merytorycznego i technicznego.

## 3. Zakres, właściciele wyników i planowanie

Przed dodaniem, przeniesieniem, podziałem, scaleniem, audytem lub wycofaniem materiału przeszukaj aktywne i archiwalne źródła. Ustal kanonicznego właściciela definicji, twierdzenia i dowodu, zweryfikuj hipotezy, blob i status audytu. Wykorzystuj istniejące dowody oraz stabilne etykiety LaTeX i cele odsyłaczy, nawet gdy identyfikatory zawierają historyczną terminologię.

Aktualizuj plan i inwentaryzację zgodnie z rzeczywistymi decyzjami, zakresem i dowodami; nieznane statusy pozostaw jawne. Propozycja w planie nie stanowi zgody na rozszerzenie zakresu.

Podczas audytu naprawiaj błędy, brakujące hipotezy, uzasadnienia i konieczne luki istniejących przykładów. Opcjonalne twierdzenia, lematy, przykłady, kontrprzykłady, wyjaśnienia, rysunki i połączenia zgłaszaj osobno z uzasadnieniem i proponowanym miejscem. Nie dodawaj ich bez zgody użytkownika, w szczególności nie dodawaj nowych przykładów bez zgody. Sama propozycja nie zeruje stabilizacji; kontynuuj zaplanowany audyt.

## 4. Standard treści matematycznej

### 4.1. Definicje i notacja

- Każde nowe pojęcie i każdy niestandardowy lub wieloznaczny symbol matematyczny zdefiniuj **przed pierwszym użyciem** w treści, twierdzeniu, dowodzie, przykładzie, rysunku lub podpisie. Jeśli definicja znajduje się wcześniej w Bibliotece, podaj jawny odsyłacz do niej przed użyciem i przypomnij znaczenie symbolu, gdy kontekst jest niejednoznaczny. Nie zakładaj znajomości mniej oczywistych oznaczeń ani nie wyjaśniaj ich dopiero po użyciu. Definicja operacji powinna określać jej argumenty, wynik i regułę działania; samo podanie nazwy nie wystarcza. Kontroluj kolejność definicji i pierwszych użyć podczas każdego audytu DG-01; wykryta luka wymaga lokalnej naprawy. Nie wprowadzaj nowych konwencji globalnych przez mechaniczną zamianę symboli.

### 4.1a. Obowiązkowa bramka kompletności definicji i sformułowań (DK-01, decyzja 08.12.2026)

**R3 — kompletność matematyczna** oraz **S3 — kompletność redakcyjno-semantyczna** są od 08.12.2026 obowiązkowymi, oddzielnie ocenianymi kryteriami DK-01. Każda definicja, lemat, twierdzenie, wniosek, konstrukcja, przykład i istotne sformułowanie w tekście ciągłym musi spełniać oba. R3: wszystkie hipotezy konieczne do sensowności i prawdziwości, kompletne warunki definicji, istnienie i dobre określenie konstrukcji, jednoznaczność tam, gdzie jest wymagana, istotne przypadki brzegowe. S3: jawne typy i przynależność obiektów, struktury i relacje między nimi, kwantyfikatory, indeksy, dziedziny i przeciwdziedziny, notacja oraz zakres założeń lokalnych. Kontekst wolno odziedziczyć z jednoznacznego wcześniejszego ustalenia obowiązującego w danym zakresie; nie z późniejszego dowodu ani domysłu czytelnika. **Kompletność kontekstowa S3 (decyzja 15.12.2026):** zwyczajowe, jednoznaczne oznaczenia nie wymagają osobnego definiowania; ustalone oznaczenia skryptu (np. dysk i okrąg jednostkowy) wystarczy wprowadzić raz w skrypcie, o ile znaczenie pozostaje jednoznaczne. Dane i oznaczenia wspólne rozdziału lub sekcji wystarczy ustalić przed pierwszym użyciem w tym zakresie. Lokalne, nowe lub zmieniające znaczenie oznaczenia wprowadzaj jawnie przed użyciem, z potrzebnymi typami i kwantyfikacją. Nie wymagaj samodzielności każdej jednostki w oderwaniu od jej kontekstu ani zbędnych powtórzeń. Kontrola obejmuje także dowody i przykłady; E3 wykorzystuje jej wynik. Czysto notacyjna korekta bez zmiany matematyki wymaga jednego lokalnego odczytu delty bez resetowania stabilizacji, z udokumentowaniem równoważności i blobów; nie zastępuje brakujących odbiorów. Raportuj R3 i S3 osobno na każdej jednostce (PASS/defekt/otwarte, z uzasadnieniem defektu i zakresem). Brak któregokolwiek kryterium blokuje DK-01 i nowy formalny DG-01; uwzględniaj je już przy pisaniu, audycie naprawczym, każdym odczycie stabilizacyjnym i sceptycznym odbiorze. Nie są dodatkowymi rundami ani zamiennikami E3/DG-01; nie dubluj istniejących dowodów pokrycia. Historyczne dowody DK-01 uznawaj w zakresie rzeczywiście wykazanego R3/S3, a brakujące pokrycie uzupełniaj bez fikcyjnego awansu i bez powtarzania odebranych dowodów. Kryteria i klasyfikację określa dokument kampanii DK-01.

- Osobny odczyt semantyczny **każdej** definicji, twierdzenia, lematu, wniosku, przykładu i wprowadzenia oznaczeń (również poza środowiskami LaTeX). Dla każdego nowego obiektu ustal jego typ, zbiór/strukturę macierzystą, parametry, kwantyfikatory i zakres obowiązywania. Wskazuj jawnie rozszerzenie ciała, przestrzeń, pierścień, kategorię, topologię itp., a dla odwzorowań dziedzinę, przeciwdziedzinę i regułę. Odróżniaj ciało bazowe od rozszerzenia, element od rodziny/zbioru, zmienną formalną od jej wartości. Wymagaj wszystkich założeń niezbędnych do sensowności i prawdziwości wypowiedzi.
- Dopuszczalne są jawne założenia lokalne z wcześniejszego akapitu lub sekcji, o ile zakres jest jednoznaczny i czytelnik nie musi rekonstruować go z dowodu, późniejszej treści ani wiedzy specjalistycznej. Weryfikuj przypadki puste i brzegowe oraz zgodność typów przy zmianie kontekstu. Pytanie kontrolne: czy czytelnik potrafi wskazać zbiór, do którego należy każdy obiekt, i wszystkie warunki bez zgadywania? Jeśli nie — defekt blokujący.
- DK-01 to obowiązkowy składnik DG-01, nie dodatkowy pełny audyt dowodów. Przed każdym nowym formalnym odbiorem oraz podczas stabilizacji sprawdź i udokumentuj pokrycie DK-01: jednostki po etykietach lub zakresach wierszy/sekcji, wykryte niekompletności, poprawki, aktualny blob i nieprzejrzany zakres. Brak dowodu pokrycia oznacza otwartą DK-01, nie PASS; sama liczba środowisk, kompilacja ani historyczny DG-01 nie wystarczają. Nie nadawaj nowego DG-01 przed domknięciem DK-01. Automatyczna kontrola może wskazywać kandydatów, nie zastępuje odczytu semantycznego.
- Globalna kampania DK-01 obejmuje wszystkie aktywne rozdziały i szkice, także wcześniej odebrane; właściciele skryptów wykonują ją partiami, centralny koordynator zbiera dowody. Zachowaj uzyskane odbiory E3/DG-01; przy defekcie R3/S3 w odebranej jednostce stosuj jednorazową lokalną rewalidację z §5.1, bez otwierania niezmienionych dowodów i przykładów. Szczegóły: [kampania DK-01](docs/pl/AUDYT_KOMPLETNOSCI_DEFINICJI.md).

### 4.2. Dowody i przykłady (DG-01)

- Podawaj wszystkie hipotezy i kwantyfikatory. Pisz kompletne dowody na poziomie rozdziału 01 geometrii różniczkowej: uzasadniaj każdą istotną implikację, oszacowanie, konstrukcję, zmianę zmiennych, granicę, rozróżnienie przypadków i zastosowanie twierdzenia. Nie zastępuj istotnych kroków słowami „oczywiste”, „analogicznie”, „standardowo” ani ćwiczeniami.
- Przy zastosowaniu twierdzenia wskaż wynik i stabilny odsyłacz, zweryfikuj wszystkie hipotezy i wyjaśnij użycie konkluzji. Nie powielaj niepotrzebnie dowodów.
- W rachunkach podawaj pośrednie równości i nierówności, obiekty, dziedziny oraz uzasadnienia przejść. W konstrukcjach sprawdzaj istnienie, dobre określenie i wszystkie wykorzystywane własności.
- Ten sam rygor dotyczy przykładów, kontrprzykładów, uwag z argumentacją i rachunków w tekście. Uwzględniaj istotne przypadki wyjątkowe, brzegowe, zdegenerowane i zerowymiarowe.
- Brak istotnego uzasadnienia jest defektem, nie opcjonalnym wzbogaceniem. Przy dużym zakresie dziel audyt na ograniczone kolejne części; pozostaw rozdział otwarty do uzyskania pełnego pokrycia.
- W plikach chapters/pl/ preferuj samowystarczalny TikZ, gdy pozwala uniknąć zewnętrznych grafik lub kodu.

## 5. Procedury audytowe

### 5.1. Wspólne reguły stabilizacji i dowodów

Pełny odbiór matematyczny dowodów i pozostałych jednostek teoretycznych ma ścieżkę 2+1: dwa odrębne, kompletne, czyste odczyty po ostatniej istotnej poprawce, następnie odrębny sceptyczny odczyt. Od 07.12.2026 przykłady, kontrprzykłady i rachunki pełniące ich funkcję wymagają tylko 1+1: jednego czystego audytu po ostatniej istotnej poprawce oraz odrębnego sceptycznego odbioru. Każdy odczyt obejmuje poprawność, hipotezy, szczegółowość, język, notację i istotne odsyłacze na zgodnych źródłach i zależnościach. Poprawność rachunkową danego przykładu weryfikuj od podstaw tylko raz i dokumentuj wynik. W następnych odczytach korzystaj z tego dowodu na zgodnych źródłach i zależnościach; nie powtarzaj obliczeń ręcznych ani testów numerycznych lub symbolicznych wyłącznie dlatego, że zmieniła się faza audytu. Ponów tylko rachunki dotknięte zmianą danych, metody lub istotnych zależności albo konkretną, uzasadnioną wątpliwością. Głównym celem dalszych odczytów jest adekwatność rozpisania rozwiązania: trudne i nieoczywiste przejścia, konstrukcje oraz zastosowania twierdzeń uzasadniaj szczegółowo, elementarne rachunki mogą być skrótowe, o ile pozostają czytelne i odtwarzalne. Sceptyczny odbiór sprawdza również hipotezy, logikę, przypadki brzegowe i odsyłacze, ale nie wymaga ponownego przeliczenia już zweryfikowanych rachunków. Dowód twierdzenia nie staje się przykładem przez zmianę nazwy środowiska. W DG-01 wykorzystuj udokumentowany odbiór przykładów 1+1, bez wymagania drugiej stabilizacji tych samych jednostek.

**Wyjątek obowiązkowy: naprawy R3/S3 wcześniej odebranego materiału (decyzja użytkownika 09.12.2026).** Jeżeli jednostka ma już udokumentowany odbiór DG-01 lub E3, naprawa kompletności R3/S3 (w tym uzupełnienie brakujących hipotez, typów, kwantyfikatorów, definicji, kontekstu lub odpowiadającego im uzasadnienia) nie zeruje uzyskanej stabilizacji ani odbioru. Po poprawce wykonaj **jeden lokalny odczyt** wyłącznie zmienionego sformułowania i odpowiadającego mu dowodu, konstrukcji lub przykładu: potwierdź R3/S3 oraz że dowód lub rachunek nadal jest poprawny i stosowalny przy uzupełnionych warunkach. Nie wykonuj 2+1, 1+1, dodatkowego sceptycznego odczytu ani pełnego E3/DG-01 ponownie; nie otwieraj niezmienionych jednostek. Jeżeli poprawka rzeczywiście zmienia zastosowanie innej jednostki, sprawdź tylko dotknięty fragment tego zastosowania. Po czystym odczycie przejdź dalej; jeżeli wykryto błąd, napraw go i odczytaj raz poprawiony zakres. Wykorzystaj już istniejący czysty odczyt po ostatniej zmianie — nie powtarzaj go dla nowej procedury. Zapisz zakres, stare i nowe bloby, dowód wcześniejszego odbioru i wynik jednorazowej rewalidacji. Zachowaj statusy merytoryczne, dowody i historię; aktualne CI/PDF rozlicz osobno, bez przypisywania starym przebiegom nowych wejść. Wyjątek nie nadaje brakującego E3/DG-01 i nie obejmuje nowego materiału ani zmian matematycznych wykraczających poza naprawę kompletności. Ma pierwszeństwo przed ogólnymi regułami resetowania i kolejkami w §5–7 oraz dokumentach E3, DG-01, DK-01.

Audyt z konieczną poprawką nie jest czysty. Poza powyższym wyjątkiem istotna korekta matematyczna, redakcyjna lub semantyczna zeruje stabilizację tylko dotkniętego zakresu. Korekta techniczna lub językowa bez zmiany znaczenia nie zeruje jej, jeśli udokumentowane porównanie potwierdza niezmienność dowodów, przykładów i celów odsyłaczy; zapisz stare i nowe bloby oraz wynik porównania. W razie wątpliwości ponów audyt dotkniętego zakresu.

Nie utożsamiaj kompilacji z audytem ani odrębnych odczytów z niezależną recenzją ludzką. Historyczny PASS, liczba dowodów lub przykładów i długość tekstu nie zastępują dowodów pokrycia aktualnego źródła.

### 5.2. Nowy materiał (również dopiski do istniejących rozdziałów)

1. Przygotuj materiał zgodnie z DG-01 i E3, bez nadawania statusów.
2. Wykonaj potrzebne audyty naprawcze, następnie stabilizację dowodów +2, a przykładów +1 według §5.1.
3. Przeprowadź merytoryczny odbiór E3 i DG-01, wykorzystując dowody z odczytów i sprawdzając braki oraz przypadki brzegowe. Czysty odbiór może być sceptycznym potwierdzeniem +1, jeśli spełnia wszystkie jego wymagania; w przeciwnym razie wykonaj brakujące potwierdzenie. Nie powielaj mechanicznie audytów ani nie dopisuj fikcyjnych wpisów. Istotna poprawka wymaga ponownej stabilizacji i odbioru zmienionego zakresu.
4. Włącz odebrany materiał do skryptu, sprawdź lokalne zależności i wykonaj odbiór techniczny (§6). Zaktualizuj rejestry i nadaj formalne statusy wyłącznie na podstawie wymaganych dowodów. Przejdź do następnego uzgodnionego rozdziału.
5. Po zakończeniu całego uzgodnionego zakresu rozbudowy wykonaj globalny audyt według §7.

Ta kolejność ma pierwszeństwo w przypadku rozbudowy i nie otwiera wcześniej zaliczonych, niezmienionych rozdziałów.

### 5.3. Istniejący materiał bez rozbudowy

Stosuj bezpośredni odbiór E3 zgodnie ze standardem przykładów; w DG-01 wykorzystuj pełne udokumentowane wcześniejsze odczyty i odbiory, uzupełniając jedynie brakujące dowody pokrycia i kontroli zgodnie z §5.1. Nie ponawiaj poprawnych audytów niezmienionego zakresu. W razie koniecznych poprawek stosuj ścieżkę 2+1 dla zmienionej teorii i 1+1 dla zmienionych przykładów, z obowiązkowym wyjątkiem jednorazowej rewalidacji R3/S3 wcześniej odebranego materiału (§5.1). Nie zmieniaj historycznych statusów wyłącznie z powodu zmiany procedury.

### 5.4. Rejestry i niezależny audyt przykładów

- DG-01: utrzymuj catalog/global_detail_audit.json według standardu audytu szczegółowości. Rejestruj pokrycie wszystkich jednostek, aktualne bloby i niepokryty zakres; aktualizuj rejestr po dodaniu rozdziału lub zmianie audytowanego źródła.
- E0–E3: utrzymuj catalog/example_detail_audit.json według standardu audytu przykładów, niezależnie od ogólnego audytu. Nowe rozdziały zaczynają od E0; zmienione źródło E3 wymaga rewalidacji. Sprawdzaj każdy przykład, kontrprzykład i rachunek w tekście, zapisując konkretne braki, zakres i blob. Samo E3 nie oznacza zakończenia ogólnego audytu.
- Dla istniejącego materiału pełny krytyczny audyt przykładów bez koniecznych poprawek można zapisać jako jeden direct_e3_review; po koniecznych poprawkach obowiązuje 1+1, z wyjątkiem napraw R3/S3 odebranych przykładów z §5.1. Dla nowych przykładów również obowiązuje 1+1 zgodnie z §5.2, bez dublowania odczytów. Wcześniejsze ważne odbiory zachowują moc.
- Kolejkę wybieraj deterministycznie z catalog/example_detail_queue.json za pomocą node scripts/example_audit_queue.mjs lub odtwórz wybór z aktualnego katalogu, rejestru i blobów, gdy brak checkoutu. Uwzględnij active_books i bootstrap_enabled przed domyślną kolejką. Pracuj po jednym skrypcie w kolejności katalogowej; zakończ ograniczoną kampanię na jej granicy i zachowaj odroczone wpisy. Ograniczenia kampanii dotyczą wyłącznie domyślnej kolejki samodzielnych audytów przykładów, nie innych prac zleconych przez użytkownika. Aktualna konfiguracja kampanii znajduje się w pliku kolejki. Selektor nie nadaje E3.
- Rejestruj blokady zamiast pomijać jednostki. Odbiór techniczny przykładów grupuj według skryptu po bezpośrednim audycie lub stabilizacji. Uzgadniaj rejestry z kanonicznym katalogiem przy scalaniu gałęzi.

## 6. Odbiór techniczny i formalne statusy

Oddzielaj odbiór merytoryczny od technicznego. Podczas tworzenia, audytów naprawczych, stabilizacji i sceptycznego odbioru stosuj tanie kontrole statyczne składni, środowisk, makr i odsyłaczy; nie uruchamiaj rutynowo kosztownego CI po każdej iteracji. Po zakończeniu odbioru matematycznego rozdziału wykonaj lokalne CI jego rzeczywistego zakresu i zależności kompilacyjnych oraz kontrolę PDF. Globalne CI skryptu, resolvera i końcowy PDF wykonaj po globalnym audycie spójności całego uzgodnionego zakresu. Jeżeli nie ma izolowanego workflow, wykorzystaj najmniejszy istniejący bezpieczny zakres, jawnie dokumentując ograniczenie.

Wcześniejsze CI odpowiednie do ryzyka jest obowiązkowe przy zmianach wspólnych makr, preambuł, numeracji, aliasów, resolvera, aplikacji, infrastruktury lub innych zmianach o skutkach między skryptami. Złożone rysunki mogą wymagać wcześniejszej celowanej kompilacji. Commity raportów, rejestrów i planów bez zmian wejść walidacji nie powinny uruchamiać kosztownych workflow. Zachowaj tanie kontrole poprawności samych rejestrów i wszystkie wymagane bramki bezpieczeństwa. Od wdrożenia c8d023e mechanizm zakresowych żądań CI jest dostępny na gałęzi roboczej; pełny odbiór powdrożeniowy pozostaje otwarty. Stosuj [instrukcję żądań CI](docs/pl/CI_ZADANIA_ODBIORU.md): wybierz rzeczywisty workflow, użyj ręcznego uruchomienia na właściwym refie albo osobnego commitu znacznika z reviewed_sha równym jego jedynemu rodzicowi. Nie łącz znacznika z raportem, rejestrem ani zmianą źródła. Nie zakładaj, że wszystkie automatyczne wyzwalacze są wyłączone. Odróżniaj lekki odbiór treści Atlasu od pełnego odbioru aplikacji; wynik jednego nie zastępuje drugiego.

Po odbiorze matematycznym wykonaj odpowiednie pełne CI dla końcowych źródeł i zależności kompilacji, napraw usterki do PASS, zachowaj niezbędne przebiegi LaTeX do stabilizacji odsyłaczy i obejrzyj końcowy PDF. Wykorzystaj istniejący udany przebieg, jeśli wejścia są niezmienione. Ponów kompilację po błędzie lub zmianie wpływającej na wynik albo zależności; nie powtarzaj identycznych udanych przebiegów bez potrzeby. Nie osłabiaj ani nie wyłączaj automatycznych bramek bezpieczeństwa i walidacji.

Formalne E3 i DG-01 wymagają właściwych dowodów merytorycznych oraz technicznych, w tym CI i kontroli PDF. Dokumentuj osobno zakres audytu, bloby, przebieg CI i dowody kontroli PDF.

## 7. Globalny audyt spójności

Wykonaj go po zakończeniu wszystkich uzgodnionych rozszerzeń i uzyskaniu E3 oraz DG-01 przez wszystkie rozdziały skryptu, nie po każdej partii. Bieżące lokalne kontrole pozostają obowiązkowe.

Sprawdź także istotne zależności między skryptami: istnienie i semantykę odsyłaczy, kolejność definicji, zgodność hipotez, cykliczność logiczną na poziomie wyników, nieuzasadnione duplikaty, luki po migracjach, notację i terminologię. Cykle odsyłaczy tematycznych mogą być poprawne; cykle zależności dowodów i definicji są niedopuszczalne.

Napraw wykryte problemy, ponów odpowiednie kontrole E3/DG-01 i stabilizację istotnie zmienionego zakresu zgodnie z §5.1 (naprawy R3/S3 odebranego zakresu: jeden lokalny odczyt), odbierz technicznie zmienione wejścia i końcowy skrypt oraz uaktualnij rejestry na aktualnych blobach.

## 8. Terminologia

- Globalnie **zwartość ciągowa**, **ciągowo zwarty** (z odpowiednią fleksją), nie „zwartość sekwencyjna” ani „sekwencyjnie zwarty”. Bramka CI obejmuje wszystkie polskojęzyczne źródła TeX; zachowuj stabilne identyfikatory.

Stosuj szczegółowy standard terminologiczny i reguły CI, również w tytułach, podpisach, planach i audytach. Nie wykonuj ślepych zamian naruszających fleksję lub znaczenie.

- A∪B: „suma zbiorów” lub „suma mnogościowa”, nie „unia”; odróżniaj od sumy algebraicznej U+W.
- Równość testująca niezależność liniową: „warunek niezależności liniowej wektorów”, „równość z warunku niezależności liniowej” lub „równość świadcząca o zależności”, nie „relacja liniowa”. Termin „relacja” pozostaje poprawny w teorii zbiorów, równoważności i porządkach.
- Nie używaj samodzielnego rzeczownika „dual”; stosuj „przestrzeń dualna”, „przestrzeń sprzężona” lub „przestrzeń funkcjonałów liniowych”. Przymiotniki dualny/dualna/dualne są dopuszczalne.
- Wielomian „rozkłada się nad K na czynniki liniowe” lub „na czynniki nierozkładalne”, nie „rozszczepia się”; nie używaj „rozszczepiony wielomian” ani „rozszczepienie wielomianu”. Rozszczepienie zachowaj w odmiennych kontekstach, np. ciągów dokładnych.
- Chart: „mapa”, „mapa współrzędnych”, „mapa lokalna”, „mapy atlasu”, „dziedzina mapy”, „zmiana map”, nie „karta”. Mapping/map jako funkcja: „odwzorowanie”.
- „Spełnia pierwszy/drugi aksjomat przeliczalności”, nie „pierwszoprzeliczalna” ani „drugoprzeliczalna” (także warianty rozdzielne).
- Zawsze „liczba kardynalna” z właściwą fleksją i rodzajem żeńskim (np. liczba kardynalna Mahla, mierzalna, silnie nieosiągalna, słabo zwarta liczba kardynalna), nie „kardynał”.
- „Liczby hiperrzeczywiste” i właściwe formy fleksyjne, nie „liczby hiperrealne”.

Zachowuj historyczne stabilne etykiety, nazwy plików i angielskie identyfikatory.

## 9. Listingi kodu

Wszystkie preambuły skryptów i eksportu Atlasu mają używać generowanego bloku latex/pl/code-listings.tex. Jawnie podawaj language=Python lub language=Julia, zachowuj aliasy. Stosuj [standard kodu](docs/pl/standard_kodu.tex.md). W audytach uruchamiaj python tools/sync_code_listings.py --check; po zmianie kanonicznego stylu regeneruj przez --write. Sprawdzaj zawijanie wierszy, podświetlanie i czytelność.

## 10. Lista kontrolna migracji tomów i rozdziałów

Przy każdym podziale, scaleniu, przeniesieniu lub renumeracji sprawdź poniższe miejsca; aktualizuj tylko rzeczywiście dotknięte wpisy. Nie uznawaj migracji za zakończoną przed walidacją.

- `chapters/pl/<id>/`, `books/pl/<id>.tex`: kompletność treści, kolejność, etykiety, importy xr-hyper; wycofaj stare kopie dopiero po porównaniu treści i walidacji celu, odsyłaczy, testów, CI i PDF.
- `catalog/books.json`, `catalog/global_library_inventory.json`: ścieżki, kolejność, liczby rozdziałów, aktualne bloby; zachowaj historyczne audyty jako dowody, nie nadawaj automatycznie PASS.
- `catalog/topic_registry.json`, `catalog/iteration_6_chapter_renames.json`, `catalog/new_chapters.json`, `catalog/*migration*.json`, `catalog/*audit*.json`, `catalog/example_detail_queue.json`: sprawdź aktywne odwołania, mapowanie starych ścieżek i statusy; nie przepisuj historii.
- `tools/generate_measure_manifests.py`, `catalog/<id>_manifest.json`: obsługa nowych tomów, generowanie i --check po zapisaniu źródeł; odroczenie manifestów jawnie oznacz jako oczekujące.
- `application/config/`, `application/data/AUDYT_ROZDZIALOW.csv`, `application/backend/`, `application/frontend/`, `application/scripts/`, `application/tests/`: sprawdź rejestry identyfikatorów, aliasy, indeksowanie, graf, odsyłacze i testy; indeksy generowane przebuduj właściwym narzędziem.
- `README.md`, `docs/`, `tests/`, `scripts/`, `.github/workflows/`: sprawdź listy tomów, stare ścieżki, testy regresji, filtry uruchomień, kolejność kompilacji, artefakty PDF.
- Wyszukaj stare ścieżki i identyfikatory w całym aktywnym repozytorium. Zachowaj stabilne etykiety LaTeX; sprawdź odsyłacze w obu kierunkach, brak duplikatów, zgodność katalogu z plikami oraz kompletność migracji.
- Uruchom testy i kompilację do stabilizacji aux; nie osłabiaj CI. Raportuj commit, wynik CI, odroczone kroki i ewentualne blokady. Nie ponawiaj audytów matematycznych wyłącznie z powodu przeniesienia identycznej treści.

## 11. Optymalizacja i uszczelnienie procesu (zatwierdzone 08.12.2026)

- **Pokrycie materiałowe:** przed rozbudową skryptu zinwentaryzuj definicje, wyniki, dowody pomocnicze, przykłady, kontrprzykłady, właścicieli i zależności; uzgodnij zakres z użytkownikiem. Nie naruszaj ograniczeń §3.
- **Audyty przyrostowe:** docelowo wersjonuj jednostki matematyczne (również nienumerowane dowody, uwagi i rachunki) stabilnymi identyfikatorami i skrótami treści. Zachowuj istniejące etykiety. Rewaliduj zmieniony zakres i rzeczywiście zagrożone zależności, nie cały rozdział automatycznie. Identyczny skrót nie dowodzi poprawności przy zmianie kontekstu, hipotez, makr lub zależności. Nie nadawaj PASS jednostkom bez dowodu pokrycia.
- **Graf wpływu:** rozróżniaj zależności dowodowe, definicyjne, notacyjne, kompilacyjne i tematyczne. Wyznaczaj kolejkę rewalidacji na podstawie zmienionych jednostek i zależności przechodnich. Nierozpoznane lub niejawne zależności wymagają oceny, a nie automatycznego PASS. Cykle tematyczne nie są cyklami dowodowymi.
- **Rejestr kanoniczny:** rozwijaj istniejący catalog/audit_registry.json i jego źródła M/E, nie twórz konkurencyjnego rejestru statusów. Docelowo jeden kanoniczny model danych z rozdzielnymi zakresami E3, DG-01 i odbioru technicznego; raporty, inwentaryzacje i statystyki generuj z niego, zachowując dowody i historię. Migracja wymaga porównania zakresów i zgodności wstecznej; nie awansuj statusów na podstawie samego dopasowania ścieżek lub liczników.
- **Prace równoległe:** stosuj §2; docelowo maszynowo czytelne przydziały zakresów i kontrolę konfliktów przed zapisem. Nie nadpisuj równoległych zmian, nie wymuszaj aktualizacji gałęzi. Blokada koordynacyjna nie jest blokadą techniczną, dopóki nie wdrożono i nie sprawdzono mechanizmu.
- **Punkt wznowienia:** po każdej zakończonej partii zapisz w istniejącym planie lub raporcie ostatni zweryfikowany commit, bloby, zakres i etap, dowody odbioru, otwarte problemy, zależności, stan CI/PDF i dokładny następny krok. Docelowo generuj maszynowo czytelny punkt wznowienia z kanonicznego rejestru. Przy wznowieniu sprawdź różnice względem zapisanej wersji.
- **Bramki matematyczne:** w istniejących odczytach E3 i DG-01 kontroluj hipotezy, kwantyfikatory, dziedziny, istnienie, dobre określenie, jednoznaczność tam, gdzie jest wymagana, przypadki brzegowe, kolejność definicji, zależności, rachunki i zgodność rysunków. Sceptyczny odczyt ma aktywnie szukać kontrprzykładów i ukrytych założeń. Nie dodawaj mechanicznie dodatkowych pełnych audytów; utrzymaj 2+1 teorii i 1+1 przykładów oraz wyjątki §5.
- **Automatyzacja:** wykorzystuj istniejące walidatory, testy symboliczne i numeryczne, testy własności oraz Lean w pierwszej kolejności dla wyników o dużej liczbie zależności. Testy nie zastępują dowodu; formalizacja wymaga sprawdzenia zgodności formalnego twierdzenia z tekstem.
- **Odbiór globalny:** automatyzuj wykrywanie brakujących odsyłaczy, kolizji etykiet, nieaktualnych manifestów, cykli jawnych zależności logicznych i naruszeń terminologii. Duplikaty semantyczne, niejawne zależności, poprawność matematyczna i wizualna kontrola PDF wymagają oceny odpowiedniej do zakresu.

### Pilotaż wdrożeniowy po odbiorze infrastruktury (08.12.2026)

Przy najbliższym naturalnym wznowieniu pracy odczytaj [instrukcję pilotażu audytów przyrostowych](docs/pl/PILOT_AUDYTOW_PRZYROSTOWYCH.md), potwierdź własny przydział w planie lokalnym (identyfikator właściciela, dokładne ścieżki rozdziałów i szkiców, etap, bloby i następny krok). Nie przejmuj cudzych zakresów. Pierwszeństwo pilotażu: LIE, następnie DA i AT. Właściciel stosuje dostępne narzędzia odczytowe do następnej rzeczywiście potrzebnej partii i dokumentuje wynik oraz ograniczenia; nie odtwarza fikcyjnych historycznych odczytów i nie ponawia odebranych audytów. Brak dostępu wykonawczego oznacza udokumentowany powrót do dotychczasowej procedury, nie PASS. Na etapie pilotażu nie inicjalizuj produkcyjnego rejestru przydziałów i nie traktuj jego braku jako blokady; centralny czat uzgadnia inicjalizację po otrzymaniu rzeczywistych deklaracji. Narzędzia techniczne nie zastępują odbioru matematycznego ani nie nadają statusów. Formalny odbiór i CI/PDF według §5–7 pozostają bez zmian.

Wdrażaj stopniowo, bez zatrzymywania bieżących prac nad skryptami. Najpierw inwentaryzacja i migracja wyzwalaczy CI, następnie kanoniczny rejestr, jednostki i graf wpływu, koordynacja oraz punkty wznowienia, pokrycie i bramki matematyczne. Zasady proceduralne obowiązują od zatwierdzenia; nie oznacza to, że opisane mechanizmy techniczne są już zaimplementowane lub odebrane.
