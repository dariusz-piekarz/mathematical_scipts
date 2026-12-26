# RTPC-18 — ekstrema związane, szkic 1 (15.12.2026)

Baza rozpoznania b87eb2c4e46f117208ef4eb047b1e22def22287d, źródło produkcyjne RTPC-18 4ad7eaa5f0f741afe90a6b6664eb8477e5ce49df niezmienione. Odczyt AGENTS, standardów, planu globalnego, wcześniejszego raportu zakresowego i istniejącego odbioru AM2-26. Użytkownik zaakceptował rozszerzenie 15.12; niniejszy zakres ograniczony do jednej nieaktywnej sekcji, bez zmian AM2/FSG. Brak awansu statusów i formalnej aktywacji.

## Celowana kwerenda
Odczytano pełne drzewo Git (9587 wpisów, bez obcięcia); rozpoznano dodatkowo źródła shared/pl/function_space_geometry/candidate, których nie obejmowała poprzednia kwerenda katalogu archive. Przeszukano treść czterech kandydatów:
- 01, 6f5dec0dfc447aae0119cb5fbc447084c6d0e832, 494 wiersze;
- 02, 3ac2c313210e92d6e8bca208f3d60b5dde34f786, 372 wiersze;
- 03, b058df6721ce9f6f6e1c0f9e8fe557e75ab5bd4e, 712 wierszy;
- 04, 8d8f7afb6cb29650eb1cda8bc4ff93de0ea63897, 676 wierszy.
Nie znaleziono nazwanego Lusternika–Gravesa ani Hadamarda w tej grupie. Kandydat 03 jest identyczny z aktywnym FSG-03. Aktywny FSG-03 w. 285–325 ma postać lokalną submersji i regularną poziomicę przy rozszczepieniu, w. 327–404 immersję i postać normalną przy rozszczepionym rzędzie (thm:fsg-submersion, cor:fsg-regular-level, thm:fsg-immersion, thm:fsg-split-constant-rank). Nie powielać tych dowodów, zachować FSG jako właściciela geometrii i twierdzenia o rzędzie. W FSG dowód wykorzystuje twierdzenie o funkcji odwrotnej RTPC, więc nowy dowód RTPC nie może wymagać FSG. Kontrola celowana, nie twierdzenie o nieobecności równoważnych wyników w całej bibliotece; kwerenda pozostałych archiwów i historii pozostaje otwarta.

FA-11 cb593cb1da27f83de06925d4bd3b02a64386f88d: thm:open-mapping11 w. 180, cor:quotient-open11 w. 280, cor:bounded-inverse11. Źródłowo potwierdzono ich zakres dla przestrzeni Frécheta (w szczególności Banacha); dozwolone są surjekcje bez dopełnienia jądra. AM2-01 d59f49a4be995e49ad0414898c1f0ba57d5d4f52 ma ma2:thm:finite. AM2-26 e792f0da26ad9484ec2c053e6c8bc79c9a08817b ma zgodny DG-01/E3 według etapu 3.

## Szkic
drafts/pl/extended_differentiation_integration/18-ekstrema-zwiazane.tex, commit utworzenia f72adea4afabf44c6e8930ed1be67661e49cc29c, korekta opisów ae87998560b378859e288800016d1f4719a10df2, blob ada466747a270e85f74b7ffd9f3e8bf53f22260e. Sekcja przeznaczona po funkcji uwikłanej, 478 wierszy, 9 oznaczonych jednostek (2 definicje, 1 stwierdzenie, 4 twierdzenia, 1 wniosek, 1 przykład), 6 dowodów. Zachowano także istniejący nienumerowany kontrprzykład braku jednostajnej dodatniości z AM2-26. Nie kopiowano interaktywnej ilustracji i dodatkowych przykładów euklidesowych. Kontrola strukturalna szkicu przed drobną korektą: 9 unikatowych etykiet, pusty stos begin/end, 9 różnych lokalnych ref; nie jest to produkcyjny resolver.

Przejęcie AM2-26: ma2:def:constrained-extremum -> rtpc:def:constrained-extremum; ma2:def:regular-equality -> rtpc:def:split-regular-equality; ma2:prop:equality-chart -> rtpc:prop:equality-chart; ma2:thm:lagrange-multipliers -> rtpc:thm:lagrange-split; ma2:cor:lagrange-finite -> rtpc:cor:lagrange-finite; ma2:ex:singular-constraint -> rtpc:ex:singular-constraint; ma2:thm:constrained-second -> rtpc:thm:constrained-second-split. Zachowano zasadnicze dowody, mapując odsyłacze na thm:implicit15, prop:extremum15, prop:second-chain15, rtpc:cor:finite-dimensional-minimum i zewnętrzne AM2-01/20, FA-11. Deltę i kontekst trzeba odebrać, zwłaszcza zgodność kontrprzykładu AM2-20 i sformułowanie regularności. Nie usuwać etykiet AM2 ani nie przenosić statusów automatycznie.

Dwie nowe jednostki:
1. rtpc:thm:lyusternik-graves: z otwartości liniowej surjekcji A otrzymano podnoszenie reszt z jednolitym ograniczeniem M0, bez liniowego wyboru. Na kuli kontrola DG-A <= 1/(2M0). Iterowane korekty reszty dają geometryczne zmniejszanie błędu i sumę długości < r/2; zupełność i ciągłość G dają rozwiązanie oraz oszacowanie odległości.
2. rtpc:thm:lagrange-surjective: dla obu znaków t przy h w jądrze wybór punktu dopuszczalnego p+th+o(|t|) dzięki poprzedniemu twierdzeniu. Różniczkowalność f tylko w p wystarcza do Df(p)|K=0. Funkcjonał na ilorazie ograniczony normą Df(p); FA-11 daje izomorfizm indukowany przez DG(p), stąd ciągły i jednoznaczny mnożnik. Nie wywodzi się istnienia krzywej C1 ani rozszczepionej podrozmaitości z samej surjekcji.

## Otwarte
Audyt naprawczy R3/S3 delty, w tym pełna kontrola dwóch nowych dowodów, kontekstu i przeniesionych odsyłaczy; następnie stabilizacje i sceptyczny odbiór. Dalsza kwerenda pochodnej Hadamarda i innych luk rachunku funkcyjnego, archiwów oraz grafu niejawnego. Formalizacja historycznych odbiorów RTPC-18 odrębna. Bez aktywacji, nowych przebiegów CI/PDF/resolvera i bez awansu E3/DG-01/S.
