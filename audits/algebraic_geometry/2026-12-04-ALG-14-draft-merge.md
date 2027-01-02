# ALG-14 — scalenie materiału roboczego z kanonicznym szkicem

04.12.2026. Nie włączono jeszcze rozdziału do aktywnego tomu II.

- Dotychczasowy szkic: drafts/pl/algebraic_geometry/14-kohomologia-snopow.tex, blob 32792e80f542842b522165337f0809b76f1a4740, 11 sekcji, 62 etykiety, 33 dowody, 9 przykładów.
- Materiał roboczy po matematycznym 2+1: ALG-14-kohomologia-wzgledna-draft.tex, 1393 wiersze, SHA-256 1bcb4be231dfa0a429621c436b79717a6355068050bf4751b9c48e198160209b, git blob bd5cf2e7ae771bed7f35604171db21beb26772b6. Treść odczytana z załącznika i zweryfikowana przez utworzenie identycznego blobu Git.
- Scalony szkic: commit 27087d088c4e4e6d3cb8280c1b4eee68a86c099a, blob acdd725105747868cfab266ca6123b9f21ca5033, 4656 wierszy, 11 sekcji, 69 etykiet, 35 dowodów, 14 przykładów.

## Pokrycie i decyzja

Starszy szkic zawiera pełne dowody istnienia dostatecznie wielu snopów iniektywnych, acykliczności snopów wiotkich, znikania afinicznego, porównania Čecha oraz ciągu Mayera–Vietorisa. Nowy fragment częściowo powtarza te wyniki, a część przywołuje z literatury. Nie zastępujemy pełnego dowodu słabszą wersją i nie duplikujemy definicji, rachunku skręceń, twierdzeń Serre'a ani względnej kohomologii. Zachowano wszystkie 62 wcześniejsze etykiety. Przyjęto istniejące kanoniczne definicje i twierdzenia, a nie nowe konkurencyjne nazwy.

Włączono:
1. Krzywą sześcienną bez założenia gładkości — po przykładzie stożkowej rzutowej; dodano jawne odwołanie do porównania kohomologii przy zamkniętym zanurzeniu. Przykład wyznacza minimalny próg znikania.
2. Kohomologię O(-3) nad pierścieniem dualnych liczb i niepłaską specjalizację zachowującą kohomologię — po względnej prostej rzutowej.
3. Prostą z podwojonym początkiem — przykład nierozdzielonego schematu quasi-zwartego i quasi-rozdzielonego oraz nieskończenie wymiarowej kohomologii, z jawnym porównaniem Čecha.
4. Rodzinę snopów lokalnie wolnych na P¹ nad k[s], gdzie niepłaska zmiana bazy nie zachowuje H⁰ — uzupełnia wcześniejszy kontrprzykład w dodatnim stopniu.
5. Lemat o naturalności parowania i znakach homomorfizmów łączących oraz dowód dualności dla wszystkich snopów lokalnie wolnych skończonego rzędu na Pⁿ nad ciałem. W starszym szkicu dowód dotyczył skończonych sum skręceń. Dodano lokalne objaśnienie P, pokrycia i śladu; ogólna dualność właściwa pozostaje cytowanym twierdzeniem.
6. Rachunek globalnego Ext² dla punktu na P² przez kompleks Koszula — rozwinięcie przykładu Ext¹ na P¹.

## Mapowanie odsyłaczy materiału do kanonicznego szkicu

- ga:thm:relative-p1-cohomology oraz ga:thm:projective-space-twists-cohomology → ga:thm:projective-twist-cohomology
- ga:thm:serre-finiteness-vanishing-projective → ga:thm:serre-projective
- ga:cor:projective-twist-surjection → ga:thm:serre-generation
- ga:st:serre-duality-twists → ga:thm:projective-twist-duality
- ga:sec:serre-duality zachowano z oryginalnego szkicu; nie powielono jej.
- Zachowano nowe etykiety ga:ex:doubled-origin-cohomology, ga:ex:relative-coh-base-change-failure, ga:lem:serre-duality-connecting, ga:thm:serre-duality-projective-space. Nowe etykiety dla dotychczas nieetykietowanych przykładów: ga:ex:projective-cubic-cohomology, ga:ex:relative-p1-nilpotent-base, ga:ex:serre-p2-koszul-ext. Pozostałe robocze etykiety nie są aktywnymi etykietami Biblioteki; ich zakres pokrywają wcześniejsze wyniki kanonicznego szkicu. Pełny materiał roboczy jest zachowany w blobie podanym wyżej.

## Kontrola po scaleniu

69/69 różnych etykiet, wszystkie 62 dotychczasowe zachowane; 129 lokalnych odsyłaczy bez braków; 38 różnych zewnętrznych celów atlasref w ośmiu rozdziałach — wszystkie istnieją. TOP-23 jest rozdziałem algebraic_topology (zgodnie z walidatorem CI), nie general_topology. Zagnieżdżenie środowisk poprawne, ograniczony skan terminologiczny bez trafień. Pozostałe siedem zależności ma bloby zgodne z audytem roboczego materiału; dodatkowy TOP-23 blob 95b80c92f86eac68bd56c275e558904f7515cb4e.

CI szkicu: https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/47364978152 (w chwili zapisu kolejka). Globalna bramka standardów: https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/47364977928. Wynik niepotwierdzony.

Nie przenosimy automatycznie matematycznego 2+1 z pięciosekcyjnego fragmentu na scalony rozdział. Potrzebny jest audyt pokrycia wcześniejszego szkicu (odszukać jego raporty), kontrola punktów styku i ponowna ocena E3 i DG-01 w całym zakresie nieobjętym aktualnymi dowodami audytu. Nie włączono rozdziału do książki, nie zmieniono katalogu aktywnego ani nie nadano E3. Po odbiorze szkicu zaktualizować entrypoint tomu II, katalog, inwentarz, oba rejestry audytowe, workflow i zależności; sprawdzić globalną kompilację i PDF. Następnie ALG-01–10 zgodnie z decyzją użytkownika.
