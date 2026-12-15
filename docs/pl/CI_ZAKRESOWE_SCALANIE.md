# Zakresowe bramki integracji i trwałe dowody — projekt 12.12.2026

Decyzja użytkownika: skrypt wraz z rzeczywistymi zależnościami jest jednostką
odbioru. Istniejące, niezwiązane defekty nie blokują scalenia; nowe regresje,
błędy zakresu, nieznane istotne zależności i faktyczne konflikty Git blokują.
Nie wolno oznaczać niezaliczonych kontroli jako PASS.

## Trzy niezależne wyniki

1. Odbiór skryptu: źródła, zależności matematyczne, kompilacyjne, jawne odsyłacze,
   lokalna terminologia, E3/DG-01 i PDF. Dowód przypięty do rzeczywistych wejść
   (bloby, konfiguracja, wersja narzędzia), nie do zmieniającego się HEAD.
2. Bramka regresji: porównanie przypiętej bazy i kandydata, również odsyłacze
   przychodzące z innych książek. Nowy brak, dwuznaczność, zmiana właściciela
   odsyłacza lub kolizja w jednej przestrzeni nazw blokuje. Identyczny klucz
   etykiety w różnych książkach nie jest sam przez się defektem, jeśli resolver
   potwierdza jednoznaczne cele. Istniejące problemy poza zakresem są raportowane.
3. Globalny stan biblioteki: kompletna diagnostyka i kolejka właścicieli.
   Wynik globalny nie zastępuje bramki regresji i nie może blokować niezależnej
   książki tylko z powodu historycznego błędu. Zmiany wspólnego parsera, makr,
   schematu lub nieznanego wpływu nadal wymagają rozszerzonego odbioru.

Nie stosować prostego wyjątku po nazwie skryptu. Zakres musi obejmować wszystkie
zmienione źródła i istotne zależności. Różnice bazy po odbiorze wymagają
porównania wejść i ponownej kontroli tylko dotkniętego zakresu. Brak danych
o zależności lub brak artefaktu to stan otwarty, nie PASS.

## Trwałość decyzji leksykalnych

Stare ID zawiera hash całego pliku. Zachowujemy je, a przy zatwierdzonej
migracji zapisujemy równolegle wersjonowane ID kontekstu: ścieżka, reguła,
token, nagłówek, dokładny akapit i sąsiednie akapity oraz pozycja w akapicie.
Nie przenosimy decyzji dla niejednoznacznych identycznych kontekstów.
Zmiana kontekstu wymaga ponownego odczytu tylko danego zgłoszenia; ERROR
ma pierwszeństwo. To dowód oceny leksykalnej, nie dowód matematyczny.
Migracja jest generowana z rzeczywistych zgodnych historycznych ID, bez
usuwania ich lub automatycznego zatwierdzania nierozstrzygniętych trafień.

## Pilotaż (bez zmiany ochrony produkcji)

- tools/scoped_merge_gate.py porównuje dwa indeksy SQLite; jawne odsyłacze,
  ich tranzytywne zależności oraz wszystkie zmienione dokumenty. Osobno
  wykrywa nowe regresje globalne i zmianę właściciela odsyłacza.
- tools/check_math_standards.py obsługuje trwałe ID i eksport propozycji
  migracji (--export-context-registry); zwykła globalna kontrola pozostaje
  rygorystyczna. Nie nadpisuje rejestru.
- tools/ci_input_fingerprint.py: tożsamość jawnie zadeklarowanych wejść Git, wersji narzędzi i środowiska; zmiana niezwiązanej ścieżki nie zmienia wyniku. Nie dowodzi kompletności wejść ani PASS przebiegu.
- tools/test_scoped_merge_evidence.py: testy pozytywne i negatywne. Pilot odtwarza też dwa rzeczywiste indeksy LIE na przypiętej bazie i kandydacie.
- Kolejne wdrożenie: zweryfikować pełne indeksy na przypiętym LIE, rozliczyć
  zależności niejawne i kompilacyjne, zatwierdzić migrowany rejestr, rozdzielić
  workflow blokujący PR od globalnej kolejki, sprawdzić ochronę gałęzi oraz
  zachowanie dowodów po scaleniach. Dopiero po tym zmienić wymagane statusy
  i §2.1 AGENTS.md. Pilotaż nie jest jeszcze zgodą na merge LIE ani PASS CI.

## Przejście do routingu PR

Bramka `math-standards.yml` na PR porównuje dokładny pierwszy rodzic i syntetyczne drzewo scalenia, wyznacza skrypty z katalogu i rzeczywistych zmian, rozszerza zakres o jawne zależności oraz wykrywa nowe regresje w całej bibliotece. Nie uruchamia indeksowania dla samych raportów i znanych rejestrów audytowych. Globalna kontrola pozostaje rygorystyczna na ITER6 i przy ręcznym uruchomieniu. Jawnie wspólne wejście wymaga właściwego rozszerzonego zakresu. Nieznana zmiana blokuje decyzję routingu do czasu rozpoznania wpływu; nie uruchamia automatycznie wszystkich kompilacji. RTPC/FSG ma oddzielną decyzję zakresu: dopisek wyłącznie w katalogu LIE nie uruchamia siedmiu kompilacji, natomiast zmiana współdzielonych wejść nadal je uruchamia. To nie zastępuje niezależnych dowodów kompilacji, PDF i E3/DG-01. Brak uprawnień do administracyjnego odczytu ochrony gałęzi (403); nie modyfikowano ustawień GitHub.

Odbiór 49009224422 ujawnił, że parser celowo wyklucza suplementy z indeksu. Router rozlicza ich istnienie osobno, nie nadaje im fikcyjnych identyfikatorów ani PASS indeksowania. Weryfikuje pełną zgodność rozdziałów z indeksem osobno w bazie i kandydacie. Dodano jawne mapowanie manifestów, preambuł i szkiców oraz zakres algebraicznego workflow. Gdy wszystkie rzeczywiste wejścia parsera są identyczne, wspólny indeks jest wykorzystywany dwukrotnie zamiast ponownego budowania. Nie oznacza to automatycznego PASS kompilacji.

Zakres pełnej kontroli referencji nie jest równoznaczny z zakresem kompilacji RTPC/FSG. Zmiana narzędzi referencji wymaga ich odbioru, ale nie ponawia siedmiu niezwiązanych PDF. Dla workflow RTPC rozpoznajemy wyłącznie dokładny wrapper routingu, a wszelkie inne zmiany treści zadania validation lub wejść kompilacji wymuszają jego wykonanie. Nieznana struktura działa zachowawczo.

## Kontrakt rozdzielenia niewiedzy od zależności (15.12.2026)

- `scope_resolved=false` i `unclassified_paths` oznaczają otwarty bloker zakresu. CLI zapisuje raport i kończy kodem 2 przed budową indeksów i przed decyzją o wykonaniu kompilacji. Brak rozpoznania nie jest ani PASS, ani dowodem zależności od RTPC.
- `compile_books` zawiera rozpoznane książki kompilacyjne niezależnie od rozszerzenia zakresu kontroli referencji. Jest to zakres wstępny, nie dowód pełnego grafu zależności kompilacyjnych ani polecenie skompilowania wszystkich wymienionych książek.
- Jawne wejścia współdzielone i rzeczywiste wejścia wykonywanego workflow zachowują bramki. Nie wyłącza się ochrony gałęzi, nie nadaje PASS pominiętym testom.
- Kolejny etap: semantyczne rozpoznanie delty aliasów, własności testów i archiwów, rzeczywistych importów oraz niezależne decyzje dla pozostałych workflow (push, PR, workflow_call). Do czasu ich odbioru nie deklarować globalnego wdrożenia. Issue #58 pozostaje otwarte.

Kolejny element kontraktu: semantyczna delta `qualified_label_aliases` w niezmienionym schemacie jest wejściem kontroli odsyłaczy, nie poleceniem kompilacji. Dla każdej zmiany rozliczamy faktyczny cel, stare i nowe dokumenty oraz importerów z obu indeksów; kontrola nowych regresji pozostaje globalna. Zmiany innych sekcji konfiguracji bez rozpoznanego kontraktu nadal blokują routing. Test parsera zależny od aliasów wykonywany jest niezależnie od siedmiu PDF w bramce PR. Wyzwalacze push pozostałych workflow wymagają odrębnego rozliczenia przed odbiorem globalnym.

RTPC/FSG: zwykły push (także wywołanie z routera strukturalnego) rozlicza rzeczywistą deltę od przypiętego `github.event.before`; tylko jawne `workflow_dispatch` albo pojedynczy marker RTPC zachowują celowo pełne wykonanie. Dla aliasów na push uruchamiana jest niezależna regresja parsera. Nieznany zakres zatrzymuje job scope i zapisuje raport; pominięcie validation nie jest PASS całego workflow w przypadku błędu scope. Jest to integracja pierwszego odbiorcy wspólnego routera, nie potwierdzenie pozostałych workflow.

Własność zarejestrowanych testów migracji: zmiana testu AP lub grafu ALG uruchamia odpowiedni test niezależnie od PDF; wspólny fixture uruchamia oba. Nie wnioskujemy o własności z nieznanej nazwy pliku. Dodano inwentaryzację wszystkich workflow oraz odtworzenie routingu dwóch przypiętych historycznych drzew #58 (bez PDF i indeksowania). Tekstowy sondaż importerów archiwum jest materiałem do odbioru, nie samodzielnym dowodem nieaktywności.

Rejestr `catalog/ci_noncompile_inputs.json` wiąże konkretne, zrecenzowane bloby archiwów i preview z ich konsumentami. Nie ma globalnego wyjątku dla katalogu archive ani dla nazwy AP. Klasyfikator sprawdza tryb i SHA pliku oraz jawnych konsumentów na obu drzewach; nowy konsument lub zmieniony blob pozostaje nierozpoznany. Archiwa z tej migracji uruchamiają test AP niezależnie od kompilacji, a preview pozostają dowodowe. Produkcyjny router czyta rejestr z bazy; historyczny replay może jawnie wskazać rejestr wyłącznie w trybie route-only, bez nadawania statusu integracji. Sondaż literalny nie zastępuje kompletnego grafu dynamicznych wejść TeX.

Wspólny kontrakt decyzji PDF dla pierwszej grupy (AZ I, ALG I–III, ME, PDE): odrębna decyzja dla każdego tomu, na podstawie zakresu kompilacji oraz statycznego domknięcia literalnych źródeł TeX i producentów AUX na obu drzewach. Nieznane wejście blokuje zawężenie, a nie uruchamia wszystkie książki. Jawny marker i workflow_dispatch zachowują pełny świadomie zamówiony zakres. Historyczny replay jest tylko testem routingu, nie PASS PDF. Statyczny graf nie zastępuje przyszłego odbioru wejść dynamicznych ani śladu kompilatora.

Pierwsi odbiorcy wspólnego jobu `ci-pdf-scope.yml`: AZ I (bramka kroków TeX), ALG (osobny resolver i dynamiczna macierz wyłącznie wymaganych tomów), ME (osobna regresja i PDF), PDE (bramka całego jobu źródłowo-kompilacyjnego). Zachowano pierwotne wyzwalacze i procedury testowe. Wprowadzenie samego dokładnego wrappera nie jest zmianą wejść kompilacji; normalizacja porównuje pierwotne treści jobów. Dalsze zawężenie regresji/resolvera oraz odbiór pozostałych workflow pozostają osobne.

Druga grupa: AA/AP/TG/TR/LIE/DA/AL/KAT oraz niezależny DA, AT globalny, AT-DG-AG cross-volume i KAT. Decyzja dla grupy algebraicznej rozdziela `targets` od `aux_only`: zachowuje kolejność i warunek stabilności pierwotnego wykonania, ale pętle obejmują tylko wybrane tomy oraz rzeczywistych producentów AUX z kandydata. Jawny odbiór ręczny/marker zachowuje pierwotny zakres. Dla niezależnego DA celem jest DA, a nie każda zmiana algebry. Zależność od AP jest realna (externaldocument), nie należy jej wyłączać. Nie ma jeszcze mechanizmu bezpiecznego współdzielenia wcześniej odebranych AUX między jobami; dla realnych cykli możliwa jest szersza kompilacja. Regresje źródłowe pozostają niezależne, bez usuwania testów. Częściowe pary AT/DG wymagają osobnego zakresu rozdziałów, nie są objęte tym etapem.

Siedem audytów porównawczych AT/DG: oddzielne decyzje dla pełnego mastera AT i rzeczywistego wejścia DG. Trzy projekcje DG01–10 sprawdzają dokładną listę dziesięciu literalnych rozdziałów z workflow i preambułę mastera na obu drzewach; zmiana późniejszego rozdziału lub części mastera po \begin{document} nie wymaga tego PDF. Pozostałe cztery używają aktualnego pełnego mastera DG. Testy porównawcze pozostają niezależne. Nie rozwiązano jeszcze współdzielenia identycznych PDF między równolegle wywołanymi workflow. Test kontraktu algebraicznego sprawdza dynamiczne pętle i znormalizowane pierwotne wykonanie, nie wymusza starej pełnej listy w każdej kompilacji.

Grupa analityczna: AM1/AM2, FA (wraz z dotychczasowym blokiem DT/HA), OP, HA i pięć historycznych odbiorów AF29–33 kompilujących aktualny OP. Zostawiono istniejące kroki regresyjne i migracyjne. W AM2 odrębna decyzja dla renderera figur: zmiana samego renderera uruchamia jego test, nie kompilację książki. Gdy kompilacja jest rzeczywiście potrzebna, zachowujemy dotychczasowy bootstrap AUX; w FA zintegrowana weryfikacja nadal wymaga wszystkich trzech PDF. Deduplikacja tych wyników oraz dokładniejszy podział FA/DT/HA pozostają otwarte. Archiwalne źródła o nierozliczonym konsumencie nadal blokują, nie są zwolnione przez nazwę katalogu.

ME15-LII i GMT01–07: zachowano rzeczywisty zakres pełnego ME oraz pełnego GMT i izolowanego rozdziału. Regresje źródłowe są odrębne od PDF. Publikator statusów nie publikuje nowego PASS ani ERROR dla PDF pominiętego po poprawnej decyzji NOT_REQUIRED; w raporcie pozostaje jawne pominięcie. Nie zmieniano ochrony gałęzi; przed wdrożeniem trzeba uzgodnić wymagane statusy. Współdzielenie identycznego pełnego PDF między siedmioma audytami wymaga odrębnego mechanizmu dowodowego.

DT10–17: pierwsze osiem projekcji. Wykrywane są rzeczywiste literalne \input w workflow oraz preambuła na obu drzewach. Zachowano testy źródłowe i odsyłaczy oraz budowę AF AUX, gdy PDF jest wymagany. Zależności dynamiczne pozostają blokujące. Samo podłączenie wrappera nie jest powodem do kompilacji.

DT18–25: uzupełniono pozostałe osiem workflow tej grupy. DT18–24 zachowują dokładną projekcję narastającą. DT25 zachowuje zakres pełnego DT ze względu na dodatkową kompilację pełnego mastera. Wszystkie dotychczasowe kontrole źródłowe, odsyłaczy i logów pozostały. Nie nadano statusu nowych PDF na podstawie testów routingu.

Ostatnia grupa inwentaryzacji: AT staging, GW algorytmy i globalny, TO, AL/TS, LST/MOD/MMT/NCL, osobny NCL oraz RP I–IV. Zintegrowane kontrakty PDF zachowano tam, gdzie dotychczasowe asercje sprawdzają komplet wyjść; jest to etap bramki skryptowej, nie deduplikacja rozdziałów. GW renderer ma odrębną decyzję, analogiczną do AM2. W przypadku mathematical-library-app inwentaryzacja ujawniła odmienny zakres: pełny indeks kanoniczny, parser, testy aplikacji i przeglądarki, a nie kompilację książki. Pozostawiono ten workflow bez zmian, w tym obowiązkowy pinned checkout i ręczne odbiory 2+1; wymaga osobnego zakresowania regresji aplikacyjnych. Nie wolno zastąpić jego globalnego kontraktu bramką książkową. Dalszy etap: dokładne wejścia PDF/AUX, współdzielenie dowodów, regresje i resolver, uzgodnienie bieżącej ITER6.

## Wspólny kontrakt deduplikacji — etap dowodowy

Istniejący pilot AM2 pozostaje bez zmian. Nowy `tools/ci_pdf_receipt.py` wykorzystuje jego funkcje identyfikacji i haszowania wejść, wprowadza klucz dokładnego SHA kandydata, recepty kompilacji i walidacji oraz faktycznego środowiska. Wymaga unii recorderów, niepustych PDF/AUX/log, hashy wszystkich wejść i wyjść i niezależnej metryki pochodzenia udanego produkcyjnego runu, jobu oraz artefaktu. Zmiana AUX, toolchainu, recepty, SHA albo brak danych blokują reuse. Wynik REUSE_CANDIDATE nie jest PASS. Nie podłączono jeszcze odtwarzania artefaktów do produkcji; wymaga ono bezpiecznego pobrania z API, weryfikacji kompletności recept i środowiska, oraz ponownego wykonania kontroli konsumenta. Pierwszy etap nie pozwala na reuse między różnymi SHA. Nie obiecujemy hitów bez testu cold/warm. RP: literalny IfFileExists dla AUX znanego mastera jest jawnie rozliczanym producentem, a nie ogólną zgodą na dynamiczny odczyt.

## Pilot AF29–33: deduplikacja w obrębie jednego runu

Pięć historycznych workflow kompiluje ten sam OP, tą samą receptą latex-action. Dodano opt-in `ci-op-shared-pdf.yml`: jeden producent pełnego OP (PDF/AUX/log/FLS) i pięciu niezależnych konsumentów ze wszystkimi pierwotnymi regresjami. Przekazanie przez niemutowalny artifact-id tego samego runu, sprawdzenie SHA, run-id, attempt, recepty oraz hashy wyjść; brak artefaktu blokuje. Nie jest to cache między runami i nie zastępuje niezależnego pomiaru recorder/toolchain przy reuse historycznym. Kontrakt CI testuje realny transport Actions na jednoznacznie oznaczonej syntetycznej próbce, bez kompilacji matematyki. Nie włączono jeszcze produkcyjnych triggerów ani nie wyłączono starych bramek. Realny odbiór pilota i rozliczenie ochrony gałęzi wymagane przed ich zastąpieniem.

Odbiór transportu 49541761147: producent i kontrakt PASS, 5/5 konsumentów odrzuciło dodatkowy poziom katalogu przy pobieraniu artefaktu po ID. Log jobu 152532670673 potwierdza zgodny digest i udane pobranie; błąd dotyczy układu plików. Ustawiono merge-multiple: true przy obu pobraniach pojedynczego, dokładnie wskazanego artifact-id. Nie osłabiono kontroli członków paczki, SHA, recepty ani hashy. Wymagany ponowny test transportu, bez kompilacji matematyki.

Pilot rzeczywisty 49544988982: producent pełnego OP i 5/5 niezależnych konsumentów PASS; transport syntetyczny 49544717665 również 5/5 PASS. Dodano produkcyjny opt-in przez izolowany marker `.github/ci-requests/ci-op-shared-pdf.json`, walidowany na dokładnym rodzicu, oraz wybór `ALL` lub listy `AF29,AF30,...` (bez duplikatów). Macierz konsumentów zawiera wyłącznie żądane odbiory; producent buduje OP jeden raz. Nie dodano automatycznych triggerów zwykłych zmian i nie wyłączono istniejących bramek. Odczyt ochrony ITER6 zwrócił 403, dlatego nie zastępujemy wymaganych statusów historycznych bez potwierdzenia ich listy. Zmiany pozostają w PR infrastrukturalnym, nie nadano statusów matematycznych.

ME/GMT: siedem workflow ME24–30 (GMT01–07) ma identyczną receptę pełnego ME/GMT i kontrolę ich logów. Dodano jawny marker grupowy `ci-me-gmt-shared-pdf` i selekcję GMT01–07. Jeden producent tworzy oba pełne PDF/AUX/log/FLS; konsumenci weryfikują ścisłą tożsamość runu i wyjść, po czym wykonują oryginalną generację izolowanego rozdziału, jego kompilację, weryfikację logu, limit stron i podglądy. Regresje źródłowe (w tym migracja ME30) pozostają niezależne. Nie publikujemy historycznych statusów commitowych, nie zmieniamy starych triggerów. Rzeczywisty pilot i odbiór wymagane. Pełne skrypty przy siedmiu wybranych odbiorach: 14→2 kompilacje; 7 izolowanych pozostaje. AT/DG wymaga osobnego podziału recept pełnego i częściowego DG oraz zachowania różnych dopuszczalnych odsyłaczy.

AT/DG: porównano siedem recept i ich diagnostykę po normalizacji nazw wyników; identyczne w obrębie AT, DG01–10 i pełnego DG. Dodano jawne zlecenie grupowe `ci-at-dg-shared-pdf` z trzema niezależnymi producentami (DG tylko gdy wybrano odpowiednią parę) i siedmioma niezależnymi regresjami. Zachowano oryginalne skrypty diagnostyki, w tym odrębne listy dopuszczalnych przyszłych odsyłaczy DG. Zlecenie odrzuca wykrytą zależność od jobname; to statyczna kontrola, nie dowód pełnej równoważności. Paczki są przypięte do SHA/run/attempt/recepty i hashy PDF/AUX/log/FLS. Nie nadają statusu E3/DG-01 ani nie zastępują dotychczasowych bramek. Docelowo dla wszystkich par: 14→3 kompilacje (po trzy przebiegi każda), po odbiorze pilota.

## Rozdzielenie kontraktów PDF, regresji migracyjnych i resolvera

16 dokładnie nazwanych wejść infrastruktury PDF (testy kontraktów, wspólne workflow i pomocniki) ma osobną klasę PDF_CONTRACT_ONLY; są wykonywane w CI scope contract, a sam ich diff nie inicjuje globalnego indeksu ani RTPC. Zmiana samego routera/validatora referencji, rejestru aliasów lub źródeł nadal zachowuje konserwatywną bramkę. Pięć faktycznie czytanych raportów propozycji AP jawnie przypisano regresji AP, zamiast ignorować je jako raporty. Na zwykłym push uruchamiany jest lekki wybór dokładnie zmienionych wejść migracyjnych, a przy trafieniu odtwarzany ten sam przypięty route-only co dla PR. Nie ma nowej kompilacji ani budowania indeksu w tym kroku. Regresja grafu ALG indeksuje celowy podzbiór dokumentów, zatem nie zastępujemy jej pełną bazą kanoniczną. Reuse istniejących indeksów między różnymi runami wymaga niezależnej weryfikacji pochodzenia i pozostaje otwarty. Zachowano globalną ścisłą bramkę terminologiczną dla zwykłego push.

Pilotaże: ME/GMT #49548497794 — oba master PDF zbudowane i historyczna kontrola odsyłaczy PASS, nowy surowszy kontrakt logu FAIL (diagnostyka pdfTeX m.in. powtarzający się identyfikator page.i; brak osobnego artefaktu logów po odrzuceniu). AT/DG #49548539647 — request i trzy kompilacje PASS, 3/7 konsumentów PASS; 4/7 FAIL w historycznych regresjach tekstu/manifestu: 03_06_09_10 (2), 21_17 (3), 17_19 (2), 11_17 (1). Są to rzeczywiste blokady, nie dowód wady transportu. Nie zmieniono asercji ani matematyki, nie podmieniono statusów. Uzgodniono równoległą zmianę AZ1-35 w workflow z aktualną ITER6: zachowano test, etykietę i nazwę artefaktu, nałożono wyłącznie dotychczasowe guardy PDF. Bez kompilacji AZ.

ME/GMT: rozdzielono pierwotną bramkę pełnych PDF (rozmiar >10000 bajtów i trzy oryginalne frazy błędów) od ogólnego surowego kontraktu historycznego reuse. Polityka me_gmt_same_run dotyczy wyłącznie dokładnej paczki dwóch pełnych książek w tym samym runie; zachowuje wszystkie pierwotne kontrole, nie przenosi statusów i nie uprawnia do reuse między runami. Surowszy kontrakt nadal odrzuca m.in. zduplikowane identyfikatory PDF. Nie uznano wyniku 49548497794 za PASS; przyszły odbiór wymaga wykonawczego pilota z aktualną polityką. AT/DG: osiem historycznych asercji pozostaje otwartych po aktualizacji źródeł; wymagane rozliczenie przez właścicieli, nie automatyczne osłabienie testów.

AT/DG: rozliczenie 8 historycznych asercji z pilota 49548539647 na źródłach identycznych blobowo z ITER6 28536d1d (14/14 sprawdzonych wejść). Aktualizacja czterech testów do jawnych stopni r_k/s_k i delta^{k-1}, map inkluzji oraz minusa w klasie brzegu, ograniczeń stopnia do sfery, pełnego ilorazu wiązki skręconej i rachunku chi, kontrakcji L z pełnym znakiem Koszula. Manifest ETAP_02 uzupełniono dokładnie o nową etykietę thm:at-kunneth-complex-field; żadna historyczna etykieta nie zniknęła, liczba wspólnych 62 bez zmian. Nie zmieniono źródeł TeX ani nie osłabiono kontroli matematycznej. Odbiór czterech zmienionych testów w osobnym lekkim jobie, bez PDF.
