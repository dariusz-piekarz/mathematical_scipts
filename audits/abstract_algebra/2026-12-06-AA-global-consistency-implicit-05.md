# AA — globalny audyt spójności V: zależności niejawne AA-07, przygotowanie redukcji AA-23

2026-12-06. Odczyt na 81beec89c6c5237b59c54e2d7091e79c16bd1ff9, przed zapisem głowa 65e739e429e2db8b5203eeeab229bac9bf367b72: brak zmian AA, planu, AGENTS.md i testów AA. Bloby AA-07 80e92d9218640b868fec364f02ed9ad75e878119, AA-12 3b434de8c555b8ed7c86141e4f25947a94a77f74, AA-23 89246f6082d4d103f9d43dcc6c9c5c628983b21e, AA-24 5966b50b98f2de8ae8c857f15af6707a38968f8a.

## AA-07: ręczne uzupełnienie grafu
Skan IV błędnie przypisał odroczony dowód z nagłówkiem \begin{proof}[Dowód twierdzenia~\ref{tw:banach-tarski}] (1342–1362) do poprzedniej uwagi 07.66. Prawidłowym właścicielem jest 07.34 tw:banach-tarski (teza 943). Przenieść w interpretacji grafu blok proof, etykiety eq:8-2, eq:8-3 oraz pięć wystąpień odsyłaczy z tego bloku z 07.66 do 07.34. Odsyłacz w nagłówku jest identyfikatorem dowodzonego twierdzenia, nie przesłanką. Dane surowe IV zachować jako historyczny zapis skanera; poniższa korekta ma pierwszeństwo semantyczne. W szczególności nie wnioskować o kolejności dowodów na podstawie samej pozycji tezy 943.

Krawędzie poniżej skierowane od przesłanki do wyniku (odwrotnie niż TSV IV); wynik z wieloma przesłankami wymaga ich łącznie:
- aa:tw:free-exists (= st:grupa-slow) i tw:redukcja -> lem:pierwsza-litera -> tw:cztery-kawalki; konstrukcja P i rozróżnienie słowa pustego niezależne od geometrii (1025–1063).
- def:rownorozklad -> lem:skladanie -> wn:przenoszenie; def:rownorozklad -> lem:lancuch. Rozkład na etykietowane kopie opiera się na tej samej regule złożenia, nie na twierdzeniu Banacha–Tarskiego (969–1017).
- aa:tw:free-exists, jawna definicja SO(3), rachunek macierzy N_s i tabela modulo 3 -> lem:liczniki -> tw:wolne-obroty. Nie zakłada się istnienia wolnej podgrupy obrotów przed wykazaniem różnowartościowości rho (1075–1166).
- aa:st:free-count (= st:przeliczalnosc-f2), tw:wolne-obroty, lem:os-obrotu -> lem:wyjatkowy; D jest przeliczalny i niezmienniczy, X ma działanie swobodne (1185–1198).
- lem:wyjatkowy, rozkład na orbity i jawnie użyty aksjomat wyboru -> lem:wspolrzedne-orbitowe -> reguła eq:6-2. Wraz z tw:cztery-kawalki, tw:wolne-obroty daje tw:paradoksalnosc-x (1201–1226).
- lem:nieprzeliczalnosc, elementarna trygonometria i przeliczalność D -> lem:obrot-rozdzielajacy; wybór kąta nie wymaga wyniku o paradoksalności sfery (1233–1267).
- lem:wyjatkowy, lem:obrot-rozdzielajacy, lem:lancuch, tw:paradoksalnosc-x, wn:przenoszenie -> tw:pelna-sfera. Wzory eq:7-2 i eq:7-3 powstają w tym dowodzie, nie są oddzielnymi przesłankami tezy (1271–1290).
- tw:pelna-sfera, lem:stozki -> wn:kula-bez-srodka (1293–1310).
- lem:lancuch, niewymierność pierwiastka z 2 i jawna konstrukcja T_0 -> lem:wchloniecie-srodka (1315–1336); dowód nie korzysta z paradoksalności kuli.
- tw:pelna-sfera, wn:kula-bez-srodka, lem:wchloniecie-srodka, lem:skladanie -> tw:banach-tarski (1342–1362); 2*16*2 = 64. Etykieta docelowa jest już wyznaczona przez v, nie ma dodatkowego czynnika 2. Końcowe ruchy zachowują orientację i rozłączność obu kul.
- tw:banach-tarski -> wn:dowolna-kula; tw:banach-tarski i własności miary Lebesgue'a -> st:niemierzalnosc. Miara nie jest przesłanką tw:banach-tarski (1365–1391).
- Schemat w 1404–1420 jest podsumowaniem, nie dowodem używanym w wcześniejszych krokach.

W odczytanym łańcuchu nie stwierdzono cyklu logicznego. Odrębny problem kolejności: symbol SO(3) pojawia się w tezie 944, opis słowny dopiero 953 i definicja macierzowa 1076. Według aktualnego AGENTS.md §4 definicja/odsyłacz powinny poprzedzać pierwsze użycie. Propozycja lokalna: przenieść definicję macierzową z 1076–1078 przed tw:banach-tarski, zachować subsec:so3 jako cel i rozpocząć ją przypomnieniem oraz dowodem własności grupowych. Nie przenosić osi nietrywialnego obrotu. Dodatkowo rozróżnić przed tezą oznaczenie sumy rozłącznej podzbiorów od etykietowanych kopii; przed pierwszym użyciem w AA-07 (72) sprawdzić istniejącą definicję w poprzednich rozdziałach. Nie usuwać etykiet. To propozycje zmian kolejności, nie dokonana edycja; zakres wymaga rewalidacji.

## AA-23: gotowy wariant redukcji powtórzonego dowodu
AA-12 aa:tw:prime-local-correspondence, linie 618–663: przemienny pierścień z jedynką, zbiór multiplikatywny niezawierający zera; bijekcja przez rozszerzenie i przeciwobraz, wykazana pierwszość oraz obie tożsamości. AA-23 aa:tw:krull-localization-primes, linie 156–211: te same hipotezy (jawnie 1 w S), dodatkowo izomorfizm porządków. Kanoniczny właściciel bijekcji AA-12. W AA-23 zostawić niezmienioną tezę, etykietę i pełne uzasadnienie porządku. Wariant zamiany wyłącznie zawartości proof 165–210:

~~~tex
\begin{proof}
Założenia Twierdzenia~\ref{aa:tw:prime-local-correspondence}
z AA-12 są spełnione: pierścień $A$ jest przemienny
z jedynką, a $S$ jest zbiorem multiplikatywnym
niezawierającym zera. Twierdzenie to daje bijekcję
między rozważanymi zbiorami ideałów pierwszych
przez rozszerzenie i przeciwobraz względem
homomorfizmu kanonicznego $A\to S^{-1}A$.

Jeśli $\mathfrak p_1\subseteq\mathfrak p_2$, to każdy
ułamek z licznikiem w $\mathfrak p_1$ ma licznik
w $\mathfrak p_2$, skąd
$S^{-1}\mathfrak p_1\subseteq S^{-1}\mathfrak p_2$.
Przeciwobrazy zachowują inkluzje, ponieważ dla
dowolnego odwzorowania $f$ i zbiorów $U\subseteq V$
zachodzi $f^{-1}(U)\subseteq f^{-1}(V)$.
Obie operacje są wzajemnie odwrotne na rozważanych
zbiorach ideałów pierwszych. Jeśli więc obrazy dwóch
ideałów przez jedną z nich są zawarte jeden w drugim,
zastosowanie drugiej operacji daje tę samą inkluzję
pierwotnych ideałów. Zatem obie operacje zachowują
i odzwierciedlają inkluzje.
\end{proof}
~~~

Zachowane zastosowania: AA-23:223,237 (wymiar lokalizacji i wysokość ideału), AA-24 (lying over). Nowa krawędź prowadzi do wcześniejszego AA-12, którego dowód nie używa wymiaru Krulla. Hipotezy i konkluzja nie ulegają zmianie. Wariant usuwa powtórne dowodzenie bijekcji, nie usuwa wyniku o porządku. Przed integracją zachować także użyteczny rachunek lokalizacji ilorazu w archiwalnym źródle; sprawdzić, czy nie ma on innego aktywnego właściciela lub niezależnego zastosowania. Nie wycofywać go bez tej kontroli.

Sprawdzono cztery testy o nazwach ch23 / cross_aa12_17_23: historyczne testy ch23 dotyczą obecnie TG, zaś test cross sprawdza aktualny katalog i ogólną unikatowość etykiet, jego focus nie zawiera aktualnego AA-23. Nie ma podstaw do mechanicznego zmieniania ich oczekiwań. Nie uruchomiono testów; przed zapisem sprawdzić rzeczywiste regresje AA-23/24, manifest i rejestry zgodnie z AGENTS.md. Zmiana treści dowodu wymaga stabilizacji dotkniętego zakresu i technicznego odbioru.

Nie zmieniono kanonicznych źródeł TeX, testów, manifestu ani rejestrów formalnych. Nie wykonano CI ani PDF. Pełny graf niejawny AA-01–26 nadal otwarty: wykonano odczyt wieloetapowej konstrukcji AA-07 i konkretnej pary AA-12/23, nie zaliczono pozostałych 25 rozdziałów jako w pełni odczytanych pod tym kątem.
