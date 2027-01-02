# Zmiany lokalne — onboarding Lean, 12.12.2026

## Atlas — nawigacja w pełnym rozdziale i pasek twierdzenia

Czytnik pobiera pełny rozdział. Etykieta i źródłowy numer wiersza
kierują do miejsca w tekście, a zaznaczenia źródła mają współrzędne
całego dokumentu. Pasek jest przypięty do tezy, więc jeden zestaw
działań obsługuje twierdzenie i jego dowód. Oddzielne odznaki rozróżniają
stan kompilacji Lean i ludzką recenzję zgodności tezy.

Zakładki i prywatne notatki używają pamięci przeglądarki. Usterki są
w osobnej lokalnej bazie SQLite z etykietą, rozdziałem, opisem i stanem
zamknięcia. Kolejka od najstarszej usterki jest dostępna także poza
przeglądarką, co umożliwia rozpoczęcie następnej sesji od zgłoszeń.
Test przeglądarkowy obejmuje pełny rozdział, pasek, notatkę, zakładkę
i zapis zgłoszenia. [Polecenia i dane lokalne](manual.md#atlas--pełny-czytnik-i-kolejka-usterek)

## Lean — próba izolacji z przygotowanym magazynem Qwen

Sprawdzono rzeczywiste pliki wag w odrębnych przestrzeniach montowania
i sieci WSL. Przejściowa jednostka systemd potwierdziła te same odmowy,
sprawdzenia ścieżki i skrótów co wariant `unshare`, a dodatkowo limity
cgroup i zebranie jednostki. Pozwala to odróżnić wynik dostępu do plików
od gotowości nadzorcy inferencji. Każdy odczyt przez `/mnt/c` trwał około
139 s, więc dalsza próba czasu ma sprawdzić kopię w systemie plików Linuksa.
Przebieg i polecenia są w [manual.md](manual.md#lokalna-próba-montowania-i-sieci-na-rzeczywistych-wagach).

## Lean — magazyn Qwen z publicznym manifestem dystrybucji

Do lokalnego magazynu skopiowano sprawdzony wcześniej GGUF i trzy pliki
metadanych. Publiczny manifest Hugging Face wskazuje dokładny skrót tego
GGUF. Tag z biblioteki Ollama wskazywał inny plik, więc użyto lokalnej nazwy
artefaktu z jawnym tagiem i osobno przypięto bajty manifestu. Pozwala to
użyć istniejącego kodu Atlasu do sprawdzenia pełnego zestawu oraz odmowy
przy brakującym szablonie i niezgodnym manifeście. To przygotowanie danych
poza repozytorium. Kryteria izolacji i próbę uruchomienia opisuje
[instrukcja lokalna](manual.md#sprawdzenie-przygotowanego-magazynu-qwen).

## Lean — przygotowanie gotowych wag do lokalnej próby

Wybrano oficjalny, mały model Qwen do kontroli połączenia oraz
wyspecjalizowany Goedel do oceny tłumaczenia tez. Różne rozmiary wag
pozwalają skrócić próbę połączenia i dopiero osobno zmierzyć, czy wersja
8B mieści się w budżecie pamięci. Dla obu plików zapisano przypięte rewizje,
rozmiary, sumy SHA-256 i udokumentowane licencje. Konwersja Goedel ma osobne
pochodzenie od wag wydawcy. Wyniki porównania jakości i zużycia zasobów
pozostają otwarte do czasu wykonania próby. Przebieg lokalny i instrukcję
powtórzenia podaje [manual.md](manual.md#lokalne-wagi-do-próby-leanflow-i-lemex).

## Lean — wybór bazy Hamela ze zbioru rozpinającego

Powiązano `thm:lin-baza-z-generatorow-zorn` z deklaracją
`la01_hamel_basis_from_spanning_set`. `Basis.extendLe` wybiera bazę
z zadanego zbioru rozpinającego. Dokładne twierdzenia o obrazie
tej bazy dają oba zawierania. Wybór początkowego zbioru pustego
daje bazę wewnątrz samego zbioru rozpinającego. Test manifestu
obejmuje etykietę i deklarację, a wpis ma stan `needs_review`.

## Lean — istnienie bazy Hamela

Powiązano `thm:lin-istnienie-bazy-zorn` z deklaracją
`la01_hamel_basis_exists_and_extends`. `Basis.extend` daje bazę
indeksowaną przez rozszerzony zbiór niezależny. Równość obrazu bazy
z tym zbiorem pozwala przenieść zawieranie początkowych wektorów.
Wybór początkowego zbioru pustego daje wniosek o istnieniu bazy.
Test manifestu obejmuje etykietę i deklarację, a wpis ma stan
`needs_review`.

## Lean — kryteria bycia bazą

Powiązano `cor:lin-baza-kryteria` z deklaracją `la01_finite_basis_criteria`.
Dowód używa ograniczenia liczności rodzin niezależnych i oszacowania
wymiaru rozpiętości skończonej rodziny. Dla rodziny o liczności `finrank K V`
odrębne lematy Mathlib dają rozpinanie z niezależności i niezależność
z rozpinania. Forma lematu dla rozpinania z niezależności obejmuje
`Fin 0`. Kontrola manifestu obejmuje nazwę deklaracji i etykietę.
Wpis pozostaje `needs_review`.

Po pierwszym zdalnym audycie zmieniono dowód dolnego ograniczenia
liczności. `congrArg` przenosi równość podprzestrzeni na równość
wymiarów. `finrank_top` identyfikuje wymiar maksymalnej podprzestrzeni
z wymiarem `V`, dzięki czemu oszacowanie daje liczbę generatorów
co najmniej równą temu wymiarowi.

## Lean — kryteria skończonej wymiarowości

Powiązano `thm:lin-skonczona-wymiarowosc` z deklaracją
`la01_finite_dimensional_characterizations`. `List.TFAE` wyraża
równoważność trzech warunków z rozdziału. Mathlib dostarcza wybór
bazy spośród generatorów oraz ograniczenie liczności rodzin
liniowo niezależnych w przestrzeni o skończonej bazie. W przeciwnym
kierunku ograniczenie zastosowano do dowolnej bazy po przeniesieniu
jej indeksów przez `ULift`. Otrzymane skończone typy indeksów zapisano jako
`Fin n`, z uwzględnieniem `Fin 0`. Test manifestu obejmuje nową etykietę
i deklarację. Wpis pozostaje `needs_review`.

## Lean — wymiar podprzestrzeni

Powiązano `thm:lin-wymiar-podprzestrzeni` z deklaracją
`la01_subspace_dimension`. Instancja Mathlib dla podprzestrzeni
daje jej skończoną wymiarowość. Dwa lematy wymiarowe dają
nierówność i warunek `W = ⊤` przy równości, a `finrank_top` daje
implikację odwrotną. Wymiar w Lean jest liczbą naturalną i obejmuje
zero. Dopisano etykietę oraz deklarację do kontroli manifestu.
Wpis pozostaje `needs_review`.

## Lean — wymiana Steinitza

Dodano deklarację `la01_steinitz_exchange` i powiązano ją ze stabilną
etykietą `thm:lin-steinitz`. Dowód korzysta z uzupełniania bazy z tego
samego pliku. Z ograniczenia liczności wybranej bazy wynika, że można
przypisać wektorom niezależnym różne pozycje generatorów spoza tej bazy.
Funkcja wynikowa wymienia wektory dokładnie na tych pozycjach. Jej obraz
zawiera wybraną bazę, więc rozpina całą przestrzeń.
Obie deklaracje pozostają `needs_review`.

## Lean — uzupełnianie rodziny niezależnej do bazy

Powiązano `thm:lin-uzupelnianie-skonczone` z deklaracją
`la01_extend_independent_from_generators`. `Sum (Fin r) (Fin m)`
oznacza pozycje w dwóch rodzinach, a zbiór wybranych pozycji zawiera
obraz pierwszej rodziny. Lemat Mathlib rozszerza niezależność na wybrany
zbiór indeksów. Rozpiętość tego zbioru obejmuje wszystkie generatory,
więc stanowi całą przestrzeń. Test manifestu sprawdza kanoniczną
etykietę i deklarację. Wpis pozostaje `needs_review`.

## Lean — współrzędne w bazie Hamela

Powiązano twierdzenie `thm:lin-wspolrzedne-hamela` z deklaracją
`la01_hamel_basis_coordinates`. Izomorfizm `Module.Basis.repr`
ma wartości w rodzinach o skończonym nośniku. Teza określa jawnie
sumę po nośniku, istnienie i jednoznaczność współczynników oraz oba
wnioski dla pustego zbioru indeksów. Rozszerzono oczekiwane pary
identyfikator–etykieta w teście manifestu. Wpis ma stan `needs_review`.

## Lean — jednoznaczność współrzędnych w skończonej bazie

Powiązano twierdzenie `thm:lin-wspolrzedne` z deklaracją
`la01_finite_basis_coordinates`. Dowód używa `Module.Basis.equivFun`
jako izomorfizmu liniowego. Reguła odwrotna oblicza sumę wektorów
bazowych ze współczynnikami. Zastosowanie izomorfizmu do równości
tego wektora z wektorem wejściowym daje jednoznaczność także
w wymiarze zero. Wpis manifestu ma stan
`needs_review`. Istniejąca kontrola manifestu wymaga dokładnej etykiety
i deklaracji.

## Lean — jednakowa liczba elementów baz skończonych

Powiązano istniejący wniosek LA-01 `cor:lin-bazy-rowna-liczba` z deklaracją
`la01_finite_bases_same_length`. Dwie bazy tej samej przestrzeni są
indeksowane przez `Fin n` i `Fin m`. Wynik Mathlib utożsamia obie
liczności z wymiarem `Module.finrank K V`. Dowód ma tę samą konkluzję co
wniosek w skrypcie i korzysta z twierdzenia o wymiarze dostępnego
w Mathlib. Wpis manifestu ma stan `needs_review`. Rozszerzono oczekiwany
zestaw par identyfikator–etykieta w istniejącym teście, który sprawdza
również unikalność etykiety, ścieżkę źródła i deklarację Lean.

## Atlas — regresje względnego Hurewicza i brzegu trójkąta

Wzorce AT-06 używały brzegu bez stopnia i względnych grup homotopii bez
punktu bazowego. Asercja brzegu sprawdza całą równość z `\partial_2`.
Wzorce stopnia 2 sprawdzają oba ilorazy grup w bazie `x_0` i hipotezę
o grupie `\pi_1(A,x_0)` w tym samym fragmencie dowodu. Test umieszcza
lemat pięciu w odpowiednim fragmencie porównania homotopii w wyższych
stopniach. Asercje tekstowe są czułe na zmiany zapisu dowodu. Sprawdzono
osiem testów pary AT-06/DG-09.

## Atlas — regresje notacji homologii Morse’a

Uaktualniono asercje tekstowe dla torsji pierwszej grupy homologii
płaszczyzny rzutowej i różniczki okręgu. Oczekiwany iloraz i znaki
pozostały jawne. Test różniczki sprawdza obrazy obu generatorów oraz
nadal wykonuje dotychczasowe kontrole macierzy.

## Atlas — odsyłacze TOP-18 do DG-15 i DG-16

Licznik oczekiwał po jednym i dwóch użyciach odsyłaczy do twierdzeń DG-15/16.
Aktualny AT-18 ma po sześć zastosowań lub powiązań tematycznych.
Zmieniono dwie oczekiwane liczby po odczycie wszystkich kontekstów.
Test zachowuje wymaganie dokładnej liczby, właściwego celu i obiektu.

## Atlas — regresje grafu po migracji AP-07 i AP-08

Dwa testy grafu miały oczekiwania sprzed migracji całkowitości i
normalizacji Noether. Wspólna konfiguracja testów wskazuje teraz jawne
cele AP-07 i AP-08 użyte przez ALG-04. Test liczby odsyłaczy zachowuje
dwa wymagane wystąpienia linku do AP-07 i jedno do AP-08. Weryfikacja
obejmuje status rozstrzygnięcia i jednoznaczną własność etykiety.

## Atlas — test pełnego podglądu rysunków AM2-29

Drugi rysunek znajduje się za limitem 32 000 znaków domyślnego podglądu.
Test oczekiwał obu figur w skróconym tekście. Teraz otwiera pełny tekst
przyciskiem czytnika, gdy przycisk jest dostępny. Zachowano wymóg dwóch
podglądów, załadowania obrazów i istniejące kontrole wykresów. Sprawdzenie
w rzeczywistej przeglądarce wykonuje zadanie `reader-ui`.

Na `7d4469eab` ten wariant przeszedł. Późniejszy commit `bc53488a3`
otwiera pełne źródło bezpośrednio, dzięki czemu oczekiwanie na rysunki
i wykresy działa bez sprawdzania dostępności przycisku. Ten wariant
również przeszedł `reader-ui`.

## Atlas — rozliczenie CI na kandydacie L1.3

Dopisano wynik pomiaru katalogu Lean z kanonicznego indeksu oraz porównanie
identyfikatorów błędów Linux, Windows i czytnika z wcześniejszym przebiegiem.
Porównanie wskazuje zakresy AT i AM2 do rozliczenia przez właścicieli oraz
przypisuje dowód pozytywnej kontroli katalogu do dokładnego kandydata.

## L1.3 — przygotowanie recenzji semantycznej

Uzupełniono plan Lean i dziennik o porównanie 11 mapowań LA-01 oraz dowód
zgodności wejść czterech wcześniej odczytanych mapowań LST-02. Wykaz wiąże
uwagi z dokładnym kandydatem i pozwala recenzentowi ocenić każdą etykietę
osobno. Porównanie sprawdzono na blobach źródeł i plikach manifestu.
Mapowania nadal wymagają niezależnej decyzji.

## LA-01 — usuwanie zbędnych generatorów

Sformalizowano wniosek `lem:lin-usuwanie-generatorow`. Iniekcja z indeksów
podrodziny do `Fin n` zachowuje wybór różnych indeksów wejściowych i
gwarantuje skończoność podrodziny. Niezależność liniowa oraz rozpiętość
równa `⊤` wyrażają warunki bycia bazą. Dowód używa ogólnego wyniku
`exists_linearIndependent'` z Mathlib i przenosi rozpinanie przez
równość rozpiętości. Wykazuje istnienie podrodziny, a algorytm
usuwania opisany w LaTeX pozostaje poza zakresem deklaracji Lean.
Brak założenia `n > 0` dopuszcza pustą rodzinę rozpinającą przestrzeń zerową.

Nowe mapowanie ma status `needs_review`. Istniejący test sprawdza etykietę
i wykaz deklaracji. Polecenia kompilacji i testu zapisano w `manual.md`.

## LA-01 — skończony charakter rozpinania i niezależności

Sformalizowano oba wnioski z `prop:lin-skonczony-charakter`. Dowód równości
zbiorów wybiera nośnik współczynników kombinacji liniowej jako skończony
zbiór indeksów. W przeciwnym kierunku stosuje monotoniczność rozpiętości
do zawierania obrazów rodzin. Druga deklaracja stosuje twierdzenie
Mathlib o ograniczeniach do skończonych zbiorów indeksów. Oba sformułowania
obejmują pusty zbiór indeksów i zachowują rozróżnienie między indeksem
a wartością wektora.

Manifest wiąże jedną etykietę LaTeX z dwiema deklaracjami w stanie
`needs_review`. Istniejący test sprawdza etykietę i wykaz deklaracji.
Polecenia kompilacji i testu zapisano w `manual.md`.

## LA-01 — kryteria niezależności liniowej

Sformalizowano dwa kryteria z `lem:lin-niezaleznosc-kryteria`. Pierwszy dowód
łączy iniektywność odwzorowania kombinacji liniowej z istnieniem i
jednoznacznością współczynników typu `Finsupp I K` dla każdego wektora
w rozpiętości. Drugi stosuje twierdzenie Mathlib do obrazu zbioru indeksów
po usunięciu jednego indeksu. Zachowuje to sens także dla rodzin z
powtórzeniami, gdzie usunięcie indeksu różni się od usunięcia wartości.
Obie deklaracje dopuszczają pustą rodzinę.

Manifest wiąże jedną etykietę LaTeX z dwiema deklaracjami w stanie
`needs_review`. Istniejący test sprawdza etykietę oraz wykaz deklaracji.
Polecenia kompilacji i testu zapisano w `manual.md`.

## LA-01 — reguły rozpiętości

Dodano formalizację istniejącego stwierdzenia `prop:lin-span-reguly`.
Pierwsze dwie deklaracje korzystają z `Submodule.span_mono` i
`Submodule.span_eq`. Trzecia porównuje zbiór wektorów w rozpiętości
`A ∪ B` ze zbiorem wszystkich sum po jednym wektorze z każdej rozpiętości.
`Submodule.span_union` i `Submodule.mem_sup` zapewniają dokładnie tę równość.
Dowody obejmują puste i przecinające się zbiory generatorów.

Manifest wiąże jedną etykietę LaTeX z trzema deklaracjami w stanie
`needs_review`. Istniejący test sprawdza etykietę oraz wykaz deklaracji.
Polecenia kompilacji i testu zapisano w `manual.md`.

## LA-01 — minimalność rozpiętości

Dodano formalizację istniejącego twierdzenia `thm:lin-span-minimalny`.
Pierwsza deklaracja używa `IsLeast` w zbiorze podprzestrzeni zawierających
dany zbiór wektorów. Druga opisuje zbiór elementów rozpiętości jako
przecięcie indeksowane dokładnie tymi podprzestrzeniami. Dowody korzystają
z `Submodule.subset_span` i `Submodule.span_le` z Mathlib. Twierdzenia
obejmują pusty zbiór wektorów, a sama rozpiętość jest elementem rodziny
podprzestrzeni użytej w przecięciu.

Manifest wiąże jedną etykietę LaTeX z dwiema deklaracjami w stanie
`needs_review`. Istniejący test sprawdza etykietę oraz wykaz deklaracji.
Polecenia kompilacji i testu zapisano w `manual.md`.

## LA-01 — skończona rodzina właściwych podprzestrzeni

Dodano formalizację istniejącego twierdzenia
`thm:lin-skonczona-unia-nieskonczone-cialo`. Indeks `Fin (n + 1)`
realizuje warunek dodatniej liczby podprzestrzeni. `Infinite K` oznacza
nieskończoność ciała, a `U i ≠ ⊤` właściwość każdej podprzestrzeni.
Twierdzenie z Mathlib dostarcza wektor poza całą rodziną. Z równości sumy
zbiorów z `Set.univ` wynikałaby przynależność tego wektora do co najmniej
jednej podprzestrzeni. Dowód wykorzystuje istniejącą formalizację Mathlib,
a zgodność sformułowania z LaTeX pozostaje przedmiotem recenzji.

Nowy wpis manifestu ma status `needs_review`. Istniejący test obejmuje
etykietę źródłową i kompletność wykazu deklaracji. Polecenia sprawdzenia
są w `manual.md`.

## LA-01 — kryterium dla dwóch podprzestrzeni

Dodano formalizację istniejącego twierdzenia `thm:lin-unia`. Istnienie
podmodułu o zadanym zbiorze elementów reprezentuje warunek, że suma
zbiorów dwóch podprzestrzeni jest podprzestrzenią. Lean weryfikuje
równoważność z zawieraniem w jednym z dwóch kierunków. Dowód wykorzystuje
wektory z obu różnic zbiorów oraz domknięcie na odejmowanie, zgodnie
z dowodem LaTeX. Klasyczny wybór świadków jest jawny w dowodzie.

Nowy wpis manifestu ma status `needs_review`. Istniejący test obejmuje
etykietę źródłową i kompletność wykazu deklaracji. Polecenia kompilacji
i audytu manifestu są w `manual.md`.
Kompilator wykazał, że `not_forall` wystarcza do wybrania obu świadków,
więc usunięto zbędny argument z listy dla `simp`.

## LA-01 — rodziny podprzestrzeni

Rozszerzono pilotaż o przecięcia oraz sumy zbiorów rodzin podprzestrzeni
skierowanych w górę, wraz z przypadkiem rodziny liniowo uporządkowanej.
Dowody konstruują podmoduł o jawnie podanym zbiorze elementów. Kwantyfikator
ogólny w przecięciu obejmuje pusty zbiór indeksów. Dla sumy `Nonempty I`
daje podprzestrzeń zawierającą zero, a skierowanie daje wspólną podprzestrzeń
dla dodawanych wektorów. Dowód przypadku liniowo uporządkowanego wybiera
większą z dwóch podprzestrzeni i stosuje wynik dla rodziny skierowanej.

Manifest wiąże dwa sformułowania LaTeX z trzema deklaracjami w jednym pliku.
Test sprawdza etykiety, statusy i kompletność wykazu deklaracji per plik.
Oba wpisy są szkicami z otwartą recenzją semantyczną. Test manifestu
przeszedł 19/19. Kompilacja w przypiętym Lean i Mathlib potwierdziła
wszystkie trzy dowody oraz raporty aksjomatów.

## LA-01: kryterium podprzestrzeni, 12.12.2026

Problem: uzgodniony pilot L1.3 miał formalizację konsekwencji aksjomatów,
ale nie kryterium podprzestrzeni z następnego twierdzenia LA-01. Dodano
`LA01_SubspaceCriterion.lean` z dwiema równoważnościami łączącymi dokładnie
trzy warunki źródłowe. W manifeście zapisano etykietę i status `needs_review`;
test pochodzenia sprawdza obie etykiety LA-01 i listy deklaracji. Nie
zmieniono kanonicznego TeX ani uprawnień runnera.

Wpływ: pilot ma jeden dodatkowy szkic, który będzie kompilowany przez
workflow Lean. Kompromis: istnienie `Submodule K V` jest reprezentacją
warunku (i), więc zgodność tej reprezentacji z definicją w TeX wymaga
niezależnej recenzji. Lokalnie wykonano kompilację Lean (kod 0, oba aksjomaty
`propext`) i 19 testów manifestu (OK). CI Lean/Mathlib #48996456225 na
opublikowanym SHA `7a9304c665a017489c7af210a60254e26f099842`
zakończył się PASS. Pełny CI aplikacji #48996456228 zakończył się FAIL;
nie przyznano odbioru aplikacji ani zgodności semantycznej.

Problem: lokalny WSL 2 działał, ale konto Ubuntu `dariusz` nie miało `elan`,
`lean` ani `lake`; brakowało zatem lokalnej ścieżki do odtworzenia kompilacji
formalizacji z `application/lean/`.

Rozwiązanie: zainstalowano elan w profilu użytkownika Ubuntu i przygotowano
odrębną kopię wejść Lean w `/home/dariusz/atlas-lean-pilot`. Lean 4.26.0 i
Mathlib przypięto istniejącymi plikami projektu; `lake update` pobrał zależności
i gotowe artefakty. Instrukcje oraz podział na polecenia wykonane i przygotowane
zapisano w `manual.md`.

Wpływ: lokalne narzędzia Lean i Mathlib są dostępne w WSL. Nie zmieniono kodu,
konfiguracji, manifestu formalizacji ani kanonicznych źródeł `.tex` w
repozytorium. Nie przyznano nowego statusu dowodowi ani certyfikatu aplikacji.

Kompromis: kopia w systemie plików WSL przyspiesza pracę na wielu plikach
Mathlib, lecz jest odrębna od checkoutu Windows i wymaga kontroli zgodności
źródeł przed dalszym użyciem. Pełny cache zajmuje kilka gigabajtów.

Sprawdzenie: `lake --version` podało Lean 4.26.0; `git rev-parse HEAD` w
`.lake/packages/mathlib` podało
`2df2f0150c275ad53cb3c90f7c98ec15a56a1a67`; `lake update` zakończyło się
sukcesem po pobraniu i rozpakowaniu 7727 artefaktów. Krótki dowód
`example (p : Prop) : p -> p := by exact id` skompilował się kodem 0.
Próba kompilacji `LST01_SyntaxValuations.lean` trwała ponad 32 minuty bez
wyniku i została przerwana przy dużym zużyciu zasobów (ponad 80 GB odczytu,
około 0,5 GB wolnej pamięci hosta). Nie zaliczono lokalnego PASS tego pliku;
wcześniejsze wyniki CI z planu pozostają osobnymi dowodami dla swoich SHA.

## Kontrola LST-02 po onboardingu

Problem: pakiet niezależnej recenzji LST-02 dotyczy starszego commita, a
aktualny rozdział i manifest mają inne bloby. Porównano je z kandydatem:
cztery twierdzenia źródłowe i osiem deklaracji Lean nie zmieniły się;
różnice `.tex` dotyczą przykładów poza tymi twierdzeniami, a różnice
manifestu dotyczą wpisów LST-01. Wynik czterech kontroli zakresu, bloby i
ograniczenia zapisano w
`application/docs/LEAN_L13_LST02_CURRENT_SOURCE_CHECK_2026-12-12.md`.
W WSL uruchomiono 18 testów `tests.test_lean_ci_audit` — wszystkie przeszły.
Nie zmieniono statusów mapowań, źródeł matematycznych ani kodu aplikacji;
nie wykonano niezależnej recenzji semantycznej ani pełnego lokalnego Lean.
Sprawdzono ponadto, że audytor modeli skończonych i jego testy zachowały
historyczne bloby. Eksperyment z węższym importem Mathlib wykonano tylko
w pliku tymczasowym; zakończył się bez diagnostyki, więc nie przeniesiono
go do projektu ani nie przypisano mu wyniku kompilacji.
Zweryfikowano też, że defekt raportowania `draft` z issue #12 został już
naprawiony w przodku bieżącego HEAD i ma historyczny techniczny odbiór;
nie wprowadzono duplikującej poprawki.

## Decyzja o kolejności rozwoju Lean, 12.12.2026

Problem: użytkownik nie ma osoby mogącej wykonać wymagany niezależny odbiór;
dotychczasowe zakazy przejścia do kolejnych partii zatrzymywały także
rozwój szkiców. Na jego jawną decyzję zmieniono plan Atlasu i plan Lean:
po wymaganych kontrolach technicznych można kontynuować nowe partie jako
`draft`/`needs_review`, z osobnym commitem i pushem za ukończony punkt.
Dopiski w pakietach odbiorowych LST-02 i L1.4.3 wyjaśniają pierwszeństwo
nowej reguły bez przepisywania historycznych dowodów. Formalne statusy,
certyfikacja i uprawnienia do uruchamiania modelu pozostają nieprzyznane;
otwarte defekty, brak CI i cudze aktywne przydziały nadal wymagają
rozliczenia. Nie zmieniono kodu, manifestu, źródeł `.lean` ani `.tex`.
Sprawdzenie tej partii: porównanie aktualnych blobów przed zapisem oraz
`git diff --check`; nie uruchamiano kompilacji, ponieważ nie zmieniono jej
wejść.

## Szkic LA-01: konsekwencje aksjomatów, 12.12.2026

Problem: pilotaż L1.3 miał zero mapowań LA-01, mimo że pierwsza partia
formalizacji może już być rozwijana jako szkic. Wybrano istniejący lemat
`lem:lin-aksjomaty-konsekwencje` z niezmienionego AL-01 (blob
`c23cdc57f12d5737669fab1ef4cbd558e4bd9424`). Dodano cztery osobne
deklaracje Lean, bo lemat zawiera cztery merytoryczne klauzule; w manifeście
pozostaje jedno mapowanie źródłowej etykiety. Założenia `Field K`,
`AddCommGroup V`, `Module K V` obejmują dowolną charakterystykę i nie
wprowadzają skończonego wymiaru. Dowód ostatniej klauzuli używa mnożenia
przez skalar odwrotny przy `a ≠ 0`.

Zmieniono tylko nowy plik Lean, manifest, celowany test rejestru oraz
dokumentację. Rozdział LaTeX i przydział jego właściciela pozostają
nienaruszone. Stan `needs_review` zachowuje brak niezależnego odbioru;
nie przyznano certyfikatu ani uprawnień wykonawczych. Kompromis: lokalny
wynik kompilacji potwierdza deklaracje Lean, lecz nie zastępuje 2+1 na
opublikowanym SHA ani recenzji semantycznej.

Sprawdzenie: `lake env lean LA01_ScalarConsequences.lean` w WSL/Lean 4.26.0
z przypiętym Mathlib zakończyło się kodem 0; `#print axioms` zapisano w
`application/docs/LEAN_L13_LA01_SCALAR_DRAFT_2026-12-12.md`.
`python3 -m unittest tests.test_lean_ci_audit -q`: 19 testów, OK.
