# AT-27 — zakończenie pierwszej stabilizacji

2026-12-07. Kontynuacja odczytu 2026-12-07-AT-27-stabilization-01-sections-01-06.md. Źródło niezmienione: 15298d86fdf559ffdc4be7a585cbbbab858287d7. Zależności AT-23 a0b8fab593b99ad688428c7a9cbe187a4a88cbbb i AT-25 9d968947839e5c04d0c4df82ba1a814540024e48 zgodne. Wszystkie 13 unikatowych zwykłych celów odsyłaczy występują w tych źródłach lub w AT-27; 14 etykiet, bilans środowisk PASS. Odczyt aktualnych AGENTS, standardów, planu, inwentaryzacji i rejestrów.

## Powtórny pierwszy odczyt zmienionych sekcji

- §1: przesunięcie K[1]^n i znak różniczki; krótki ciąg stożka i znak morfizmu łączącego; H^n jako obiekt kategorii abelowej, odsyłacz do wcześniejszego twierdzenia o stożku. Bez kolejnych koniecznych korekt.
- §3: faktoryzacja przez podsnop z nośnikiem w Z, odtworzenie snopu wspieranego na Z przez i_*i^*, iniektywność po prawym adjunkcie. Dokładność na kiełkach i wiotkość iniektywnych. W modelu topologicznym definicja kopiełka i odsyłacz AT-23 obejmują zastosowane lokalne pary.
- §4: dokładność j_! i j^*, jednoznaczność prawego adjunktu. Lokalny model submersji jako iloczyn z kulą, orientacja włókna i przesunięcie d. Czystość jawnie pozostaje twierdzeniem wejściowym, również w przypadku d=0.
- §5: formuła Verdiera w obu kategoriach z właściwymi hipotezami, globalne kompleksy Hom, znaki przesunięcia -q, dokładność dualizacji nad ciałem, system orientacji bez założenia skończonych wymiarów kohomologii. Czysty odczyt.

§2 i §6 zaliczone w poprzednim raporcie; nie powtarzano tego samego pierwszego odczytu.

## Pierwszy odczyt sekcji 7–10

- §7: kwadrat kartezjański i zachowanie właściwości, dokładność obrazu dla skończonego dyskretnego włókna (także pustego), zgodność naturalnego porównania na każdym składniku. Wzór projekcji dla lokalnego systemu: nośnik iloczynu, otwarte ograniczenie obrazu, zachowanie iniektywnych, skończone sumy i rząd zero. Ogólny wzór oraz zmiana podstawy pozostają jawnymi wynikami zewnętrznymi.
- §8: zmiana podstawy przez zanurzenie punktu, zwartość włókna, dokładność kiełka, rozróżnienie hiperkohomologii i zwykłych wyższych obrazów. Ciąg Leraya: acykliczność f_* iniektywnych, pierwsza ćwiartka i skończona filtracja; wariant zwarty przez składanie Rf_! i obcięcia kanoniczne.
- §9: specjalizacja z jednostki adjunkcji, działanie automorfizmu nakrycia, funktorialny model stożka i konwencja bez przesunięcia. Porównanie Milnora przy izolowanym punkcie krytycznym oraz jawne hipotezy konstruktybilności. Zgodność z AT-25. Nie przypisano twierdzeniu ogólnej konstruktybilności dla dowolnych stratyfikacji.
- §10: schemat zależności, nie diagram morfizmów w jednej kategorii; różnica topologii klasycznej i étale, ograniczenie zapisu R^qf_* do pojedynczego snopu, rozgraniczenie wyników dowiedzionych i przyjętych.

## Przykłady
Dwa wcześniej poprawione przykłady: j_!≠j_* (właściwe kiełki, zanik wyższych obrazów z ściągalności małych przedziałów) i interaktywne otoczenia przekłutego dysku (wspólna retrakcja na okrąg promienia s/2) uzyskały czysty odczyt. Trzy dalsze przykłady z §8–9: x² (0,1,2 składowe, właściwość, izomorfizmy ograniczeń), zw=t (dodatnie pierwiastki wielomianu kwadratowego, radialna retrakcja pierścienia, dokładny ciąg specjalizacji, monodromia identycznościowa), z²=t (dwa punkty, iloraz k² przez przekątną, a-b i znak w charakterystyce 2) sprawdzono na podstawie rachunków udokumentowanych w audycie naprawczym. Nie powtarzano bez potrzeby wcześniejszych obliczeń. Brak zmian w TeX, 9/9 czystych odczytów, 0/9 sceptycznych.

## Regresje i technika
CI AT-27–28 47856741764 PASS na commicie 29d496d0b7a119328258b4a20eb4f2a766c7056d (aktualny blob AT-27). Globalny run 47856882394: 15 niepowodzeń testów po poprzednich poprawkach, skaner 0 błędów i 2 ostrzeżenia. Dostosowano testy AT-13–14 do rzeczywistej konstrukcji sklejania przez stożek, obu równości przejścia i aktualnie wskazanych zewnętrznych wejść dowodu Adema; AT-15–16 do kanonicznego dowodu relacji Adema w AT-14, formuły Whitneya, jawnych odwzorowań struktury HA i ich słabej równoważności, współkońcowego ogona grup abelowych i właściwych progów Freudenthala. Test AT-17 rozpoznaje drugą uzasadnioną mapę współrzędnych (stereograficzną przy q), nadal odrzuca inne wystąpienia. Commity b0657fd9aa27be9aa66c56747af2cf427598b1e3, c421136521e3f06744baa81f202b1f433721d442, 1dbc4c92e5588ed4f476ecd78e67e84d8b2c82d4. Nie oznacza to ponownego pełnego audytu matematycznego AT-13–18.
Run 47857767064 potwierdził 1 niepowodzenie (dosłowna fraza Eckmanna–Hiltona rozdzielona końcami wierszy); poprawiono dopasowanie do rzeczywistego tekstu, commit 5e13ca605a32862e12f92d8b93e06d3c17769f98. Końcowy wynik tego commitu wymaga sprawdzenia. Metryka AT/DG, pełna aplikacja, rewalidacja AT-26, odbiór PDF i przeglądarkowy pozostają otwarte. Nie obniżono progów testów, nie przyznano formalnego E3 ani DG-01.

Pierwsza stabilizacja teorii 10/10 (14 proof), druga 0/10, sceptyczny odbiór 0/10; przykłady 9/9, sceptyczny 0/9. Następnie drugi odczyt teorii sekcji 1–6 oraz odrębny sceptyczny odbiór odpowiadających im sześciu przykładów, bez ponownego liczenia poprawnych rachunków.