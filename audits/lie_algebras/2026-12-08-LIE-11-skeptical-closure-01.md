# LIE-11 — sceptyczne domknięcie merytoryczne (08.12.2026)

Odczyt wejściowy 7b5f3fb68e49e41031f06c6ff2b1b0c9dab0875b; uzgodnienie przed zapisem 6c6cbdfcc4b818c43b3513b6d1ddbbb3997e49a3. Aktywny przydział LIE-owner. Źródło chapters/pl/lie_algebras/11-twierdzenie-weyla-i-operator-casimira.tex, blob 3a92b587b657eb784db0c6d2c47bf63244fa4994, bez zmian względem raportu 03. Standardy i rejestry odczytane.

## Odrębny sceptyczny odbiór dowodów 3–4

### aa:tw:lie-whitehead-one — PASS 2+1
- Brak cyklu z Weylem: dowód nie korzysta z pełnej redukowalności, a jedynie z rozkładu algebry na ideały, perfekcyjności i wcześniejszej tożsamości Casimira. Indukcja wykorzystuje dowolny właściwy niezerowy podmoduł, nie jego dopełnienie.
- Dla trywialnego działania f znika na komutancie, który rozpina g. W przypadku nietrywialnym jądro jest ideałem półprostym, a komutujące dopełnienie jest niezerowe, półproste i działa wiernie. Nieprzywiedlność względem dopełnienia wynika z zerowego działania jądra. Także jądro zerowe jest objęte.
- Niezerowość Casimira nie jest założona dla dowolnej formy: wybrana forma śladu jest niezdegenerowana, a suma d parowań bazy sprzężonej daje d. Algebraiczne domknięcie zapewnia wartość własną na niezerowym skończenie wymiarowym M; komutowanie daje niezmienniczość przestrzeni własnej i nieprzywiedlność wymusza skalar c. W charakterystyce zero dodatnie wymiary są niezerowe w K.
- Sprawdzono znak: z warunku kocyklu zf(y)=f([z,y])+yf(z), a relacja modułu daje z(xm)=[z,x]m+x(zm). Po zastosowaniu odwzorowania tensorowego x⊗y↦xf(y) dwa składniki w nawiasie sumy kasują się, pozostaje C_B f(z). Jawne grupowanie z raportu 03 poprawne. Na jądrze obie strony są zerowe, liniowość przenosi tożsamość na sumę prostą.
- W indukcji q jest homomorfizmem modułów, qf jest kocyklem, podniesienie m jest możliwe przez surjektywność; q(f(x)-xm)=0. Różnica jest kocyklem w N, a oba wymiary maleją. Nie jest potrzebne rozszczepienie. Przypadki M=0 i g=0 pokryte.
- R3/S3 PASS: wszystkie hipotezy, konteksty, indeksy, typy i konkluzje wystarczające.

### aa:tw:lie-weyl-complete-reducibility — PASS 2+1
- Sprawdzono typy działania na Hom(W,A) oraz znak komutatora: po odjęciu dwóch rozwinięć składniki mieszane znoszą się, ostatni składnik ma znak minus przed Tρ_W([x,y]). U jest podmodułem, więc Hom(W,U) jest zachowany. Liniowy przekrój istnieje bez założenia o modułowości.
- Defekt x·s ma wartości w ker q=U, a tożsamość reprezentacji daje warunek kocyklu. Whitehead stosuje się do skończenie wymiarowego M nad algebraicznie domkniętym K. Korekta s-T zachowuje qs'=I_W i zeruje defekt; obraz jest podmodułem, przecięcie z U zerowe, rozkład każdego v jawny.
- Zstępowanie bez założenia K algebraicznie domkniętego: wzory na tensorach prostych szanują K-zrównoważenie, a alternowanie, Jacobi i tożsamość modułu przechodzą przez rozszerzenie skalarów; baza rozszerzona zachowuje iniekcję U. Macierze ad w bazie rozszerzonej pozostają takie same, więc niezdegenerowanie Killinga i półprostota zachowane.
- Istnienie modułowego rzutu nad domknięciem wynika z pierwszej części. Równania P|_U=I_U i Pρ_V(x)=ρ_U(x)P są liniowe w współczynnikach P; wystarcza baza g, a macierze po rozszerzeniu są tymi samymi współczynnikami. Gdy układ byłby sprzeczny nad K, eliminacja Gaussa dawałaby sprzeczny wiersz również nad rozszerzeniem. Rzut nad K ma niezmiennicze jądro i daje rozkład, bez potrzeby wybierania współczynników rzutu nad domknięciem w K.
- Przypadki U=0, U=V, V=0 i g=0 objęte; indukcja na wymiarze dopełnienia maleje, minimalny niezerowy podmoduł jest nieprzywiedlny. R3/S3 PASS.

## Pokrycie
Dowody 1–2 po 2+1 (raport 03), 3–4 po 2+1 (niniejszy). Oba przykłady po 1+1 (raport 03). DK-01 13/13, R3/S3 pełne; niezmienione jednostki zachowują dowody z raportów 02–03. 9 etykiet, 17 wystąpień ref, 14/14 różnych celów jednoznacznych na zgodnych źródłach 02,03,10,11, środowiska zrównoważone. Bloby trzech zależności zgodne. Nie powtarzano historycznych regresji.

## Manifest
Przeliczono SHA-256 i długości UTF-8 wszystkich 17 rozdziałów na przypiętej rewizji (odtworzony algorytm JS, sprawdzony na wektorze abc). Jedyna różnica: wpis 11, 13244 → 22477 bajtów, SHA-256 7f556daa847c02f7cd278987b1a0b5f608eff1e0722db170e12570409ceed8d5 → 6028f8ffb06a34ffe54766b1399d0c54551481d75959dc3fa50c1399062a5bcc. Przygotowany manifest blob 631f76e60068542596c721c5eb72e6b74f069249. Pozostałe 16 wpisów zgodnych; wszystkie 17 blobów źródłowych sprawdzone przed zapisem. Nie uruchomiono lokalnego generatora ani wykonawczej bramki CI.

Odbiór merytoryczny zakończony. Formalne E3/DG-01 i odbiór CI/PDF otwarte. Brak lokalnego checkoutu wykonawczego: odczyt i statyczne sprawdzenie JS, bez pełnego skanera/P2 i produkcyjnego ledger. Nie zlecano dodatkowego CI. Następnie odbiór techniczny LIE-10–11 w najmniejszym właściwym zakresie po sprawdzeniu blokady DA, bez ponawiania zakończonych audytów.
