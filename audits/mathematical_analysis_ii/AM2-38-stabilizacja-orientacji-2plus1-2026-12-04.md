# AM2-38 — celowana stabilizacja 2+1 po korekcie orientacji

Aktualny blob 9294eb78afe97338994874919da06fb23887e21f, poprawka 3806c6e450b5e1c7a690b00a5c0182b9b27a6fba. Zakres: manifold-orientation, orientation-transitions, orientation-top-form i ich bezpośrednie zależności.

## Pierwszy odczyt
Lokalna stałość znaku bazy na każdej mapie definiuje ciągły wybór orientacji. Reguła łańcuchowa daje s_tau=(s_sigma o theta) sgn det Dtheta; ponieważ znaki są w {-1,1}, równoważna jest formuła z tezy. Konstrukcja odwrotna jest niezależna od mapy pokrycia. Na dowolnej innej mapie znak lokalnie jest iloczynem znaku mapy pokrycia i znaku niezerowego wyznacznika przejścia. Odbicie współrzędnej stycznej w wymiarze >=2 zachowuje półprzestrzeń; na mapach wewnętrznych można odbić dowolną współrzędną. W przypadku formy najwyższego stopnia współczynnik w mapie jest ciągły i niezerowy, więc jego znak jest lokalnie stały; regularność formy objętości wynika ze wzoru s_sigma J_k sigma. Bez korekt.

## Drugi odczyt
Ponownie pobrano źródło: ten sam blob. Sprawdzono indukcję orientacji brzegu: wektory zewnętrzne różnią się dodatnim mnożnikiem i wektorem stycznym, znak brzegu w półprzestrzeni wynosi (-1)^k s_sigma. Dla przedziału z orientacją rosnącą mapy a+u i b-u mają znaki odpowiednio +1 i -1, a brzeg znaki -1 i +1. W dowodzie general-stokes w AM2-40 (589009f1b761c8139e03620ac0b8c0dd5dd98b28) oba lokalne wkłady są mnożone przez s_i; stosunek znaków brzegu wynosi s_i, także dla k=1. Bez korekt.

## Celowana kontrola sceptyczna
Niespójna dziedzina mapy: wymagamy lokalnej, nie globalnej stałości znaku. Na potrójnych przecięciach iloczyn znaków przejść jest zgodny z regułą łańcuchową; istnienie zgodnej rodziny znaków jest warunkiem, nie automatycznym wnioskiem. Odwrócenie orientacji zmienia wszystkie s_sigma i znak formy objętości, nie zmienia J_k. Odbicie współrzędnej normalnej nie jest dopuszczalne w mapie brzegowej półprostej; nowa definicja nie wymaga tego. Dla k=0 zachowano osobną konwencję. Dla naroży wystarcza lokalna stałość znaku na ortantach; stokes-corners korzysta z tego samego znaku w całce po wnętrzu i po regularnych ścianach. Bez nowych usterek w poprawionych jednostkach. Jest to kontrola sceptyczna w tej samej sesji, nie niezależny zewnętrzny recenzent.

Porównanie z rodzicem commitu poprawki: 12/14 proof identycznych, 8/8 przykładów i 2/2 rysunki identyczne; wszystkie etykiety zachowane. Dwa zmienione dowody po celowanym 2+1. Nie powtarzano 12 niezmienionych dowodów. Przykład orientacji brzegu przedziału pozostaje zgodny z nową definicją. Nie zmieniano TeX w tej iteracji.

## Uzgodnienie rejestrów
W drzewie 7f772b685333d696246b9bf52cc8475ecf85fc6b wszystkie 40 reviewed_blob rejestru M zgadzały się z własnymi źródłami. Rejestr E: 250/250 formalnych przykładów merytorycznie sprawdzonych, 39/40 własnych blobów zgodnych; jedyna różnica to AM2-38 (historyczny E3 na 691db2f807d4807f9a0b1927c2c5c17d87341d61). Zachować historyczny odbiór i przenieść pokrycie przykładów, nie przenosić automatycznie aktualnego PASS technicznego. W M rozdziały 01–36 mają udokumentowane zakończenie matematyczne; dla 37,39,40 wcześniejsze raporty pozostawiają pełne uzgodnienie jednostek poza proof i zależności otwarte. Obecna kontrola jest celowana, nie zastępuje tego uzgodnienia. Nie wykonano aktualnego CI, PDF ani WebGL.
