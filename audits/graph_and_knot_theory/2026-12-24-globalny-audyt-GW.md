# GW — trzy globalne przejścia kontrolne, 24 XII 2026

## Podstawa i zakres ponownej walidacji

42 aktywne rozdziały, dokładna kolejność katalogu i książki. Przyjęta
historyczna wersja d3ba57716d6353d0de2ea5df484bc87e7dd716da,
pełny odbiór 46031437836, 27 XI (415 stron); dokument
2026-11-27-final-acceptance.md. Przed aktualną rozbudową 25/42
blobów było identycznych z tą wersją, 17 różniło się. W 16 przypadkach
pełny diff historyczny obejmował wyłącznie zamiany terminów
włączenie/włożenie na zanurzenie, bez zmiany matematyki; siedemnastym
był GW-02. Nie odtwarzano bez powodu dowodów na identycznych źródłach.
Po rozbudowie GW-02 i GW-38 ponownie skontrolowano powiązane wyniki;
pozostałe zmiany są głównie językowe, notacyjne i składowe,
z wyraźnie wskazanymi doprecyzowaniami całkowania i dowodów zewnętrznych.
Nie należy utożsamiać historycznej akceptacji z nowym niezależnym
przeliczeniem każdego niezmienionego dowodu.

## I. Matematyczna spójność i zależności

Odczytano i rozliczono wszystkie 16 historycznych delt, a także
pełne delty GW-02 i GW-38. Dwa merytoryczne przejścia dla tych ostatnich
udokumentowano w raportach rozdziałowych. Sprawdzono czarną wysokość
i wszystkie przypadki napraw BST/RB, kod Prüfera, relaksacje, minimalność
etykiet, heurystyki, kryteria zatrzymania, kontrprzykłady. 5979 sprawdzeń
drzew i 402 sprawdzenia ilustracji najkrótszych dróg oraz oba skierowane
kontrprzykłady PASS. Testy przeglądarkowe wykonane w CI 51611671274
i 51612554508.

Kontrola 40 odsyłaczy wyprzedzających: są historyczne (nowe odsyłacze
dotyczą wcześniejszych definicji lub przykładu w tym samym rozdziale).
Rozdzielono odsyłacze informacyjne od wykorzystywanych wyników:
w GW-04/GW-40 twierdzenie o rozkładzie przepływu na ścieżki jest
niezależnym argumentem kombinatorycznym; w GW-43/GW-08 normalizacja
i identyczność energii opierają się na macierzach incydencji;
w GW-23/GW-24 dane Seiferta i ich prezentacja są użyte wyprzedzająco
z jawnym wskazaniem, a rachunek prezentacji nie wymaga ich zastosowania
do E8. W GW-28–30 dowody rozdzielają formuły algebraiczne, oszacowania
eliptyczne, przejście od rozwiązań Sobolewa do gładkich i warunki
generycznej regularności; odsyłacze w obu kierunkach odnoszą się do
różnych, wskazanych kroków (nie dowodzą zwartości lub generyczności
przez powołanie się na samą tezę). Nie zwiększano zakresu przyjmowanych
zewnętrznie głębokich wyników.
W GW-18 uczciwie nazwano szkic twierdzenia Alexandera o warkoczach
uwagą z podaniem miejsca pełnego dowodu (J. S. Birman, AMS 82, 1974,
część II, twierdzenie 2.1), uzupełniono źródło twierdzenia Markowa oraz
wyjaśnienie prostszej implikacji. Podano dokładnie, która część
geometrycznego argumentu jest przyjmowana. Pozostałe zaznaczone
schematy dowodów jawnie wymieniają przyjmowane wyniki analityczne
lub geometryczne.

## II. Notacja, hipotezy i DG-01/S3

Skontrolowano zakres obu nowych algorytmicznych rozdziałów oraz
całopodręcznikową zgodność typów, odsyłaczy, etykiet i konwencji.
W GW-28–32 odróżniono całkę z formy najwyższego stopnia od całki
funkcji względem miary objętości. Jawna konwencja
integracji form wskazuje rozmaitość, zmienną x i miarę, bez
nieprawidłowego mnożenia formy przez drugą różniczkę objętości;
całki wzdłuż krzywych otrzymały parametr t i granice 0,1. W GW-32
całkę z 2-formy wyrażono po rzeczywistej powierzchni reprezentującej
klasę, w razie jej istnienia. 35 wystąpień poleceń całkowania
skontrolowano pod tym kątem. Pozostałe całki GW-20/42/43 miały
jawne granice, zmienną i różniczkę/miarę. Nie ma nieucieczonych
quad/qquad. Wyraźnie odróżniono rząd macierzy, rząd części wolnej
grupy abelowej i liczbę elementów grupy skończonej; kolejność
kontrakcji grafu numeruje wierzchołki. Konwencja iloczynu hermitowskiego
liniowego w pierwszym argumencie w obliczeniach spinorowych została
jawnie określona w GW-28 i GW-30; nie zmieniano jej bez ponownego
wyprowadzenia wzorów, które korzystają z tej konwencji.

## III. Język i E3/R3

Poprawiono identyczność, odwzorowanie (mapa pozostaje nazwą
odwzorowania współrzędnościowego), iniektywność, termin zanurzenie
i literówki zanurzzenie, rząd, pełne nazwy twierdzeń i algorytmów.
Nie nadpisano etykiet ani porządku rozdziałów. Ustawione wcześniej
i nowe ilustracje pozostają przy swoich kotwicach. Usunięto
wcześniejszy overfull w GW-43 przez wydzielony wzór; drobne
korekty kompozycyjne bez zmiany hipotez. Bez przenoszenia
treści do innych skryptów.

## Lokalna kontrola techniczna

42/42 źródła, zgodność listy katalogu, 781 etykiet, 664/664
odsyłaczy (Reader), 0 duplikatów, błędów środowisk, odsyłaczy
nierozwiązanych, niejednoznacznych i kandydatów na duplikację.
489 twierdzeń i lematów, 466 bloków proof, 118 wystąpień
figure i TikZ (nie należy traktować nakładających się
środowisk jako odrębnych rysunków).
Test strukturalny strict PASS. 66 rejestracji HTML po dodaniu
GW-02, wcześniejsze kotwice i zasoby zachowane. Lokalne kompilacje
pełnego GW 426 stron; ostateczne produkcyjne CI/PDF i odbiór
rejestrów pozostają odrębnymi krokami. 

Końcowy lokalny przebieg: 426 stron, 0 ostrzeżeń LaTeX,
0 overfull, 0 underfull. Lokalny skład używa opcji babel provide=*
ze względu na brak polish.ldf; rdzeń źródeł i preambuła niezmienione.

## Bloby źródeł po globalnej korekcie

| Rozdział | Blob Git |
|---|---|
| GW-00 | `668f546489f4e806487a4870480cb863cefcb78d` |
| GW-01 | `712ae7bcaef0badba30b63815cd20ef8f48679b5` |
| GW-02 | `9297b3cd43e3f98b4661b4325802764d18ed6475` |
| GW-03 | `522c4f70d17aa18aa78304dac2c4716b6b548fa2` |
| GW-04 | `58bac2fb95f3bd0dfaf4af7a7b97eb5bae41298d` |
| GW-05 | `55d13cff5c74468254eb8fc51c2696eb5887cd05` |
| GW-06 | `9cd9314442765961d06ac4d87cadc618a6119ca5` |
| GW-07 | `d51753fcaecbb95c169c78ed82bfdef554ec5884` |
| GW-08 | `57df9406335a6e807d0149a85672878138173d53` |
| GW-09 | `86d9f50a4f164804653b6347a677fec1b24a4ca6` |
| GW-10 | `a28675185fcc264d66240784d3f01e3c82a4d00c` |
| GW-11 | `aec238e0f7571a254a706f39c9171022b78e0bd8` |
| GW-12 | `3f0af990f0fbc146e158e1d5d675675420d4bac5` |
| GW-13 | `787c3d2c7db56fba9a907be387f6c7a8c86e85d2` |
| GW-14 | `08559af84fe731e6ce729f3ace87e7c6b1a0ff1d` |
| GW-15 | `1d5628cf57498c939bf140bce79a398f43f8a11a` |
| GW-16 | `e088e9d200e68edad8f05546b50d575629fc3ab5` |
| GW-17 | `e2ae98c1f7c358c96c6ab933809b4db0f37533dc` |
| GW-18 | `342bbd1a211e73939c027de5e78afb5f42afa49a` |
| GW-19 | `359114abf5a7921af738b261f7324fc35fb2fc59` |
| GW-20 | `397d3cc3247b61f313229d9ed995536565c16e35` |
| GW-21 | `b9c501a9e867efdfe4eff2aabe51213e5bc3875e` |
| GW-22 | `48c2c4e127d6dcf619b6ba90f0fbf3d03a9d1131` |
| GW-23 | `900958823d9a5816725f7739177aac6f24506374` |
| GW-24 | `5535b287579c0ee07afcff381349c08cf654e7bb` |
| GW-25 | `09476875e78427f397cec61238d1828d1378e925` |
| GW-26 | `8caad898f394896bcbbdc5938bf0a7fe03c90c34` |
| GW-27 | `b33979c1b2d29392e0bec27f602bc2785b60f541` |
| GW-28 | `f7f714db067795df5823013ab8f4353f6498c854` |
| GW-29 | `65b5872da73b4814cca844afeea3195a203c909a` |
| GW-30 | `0c68396939f3d388859892875f1f438e66da9859` |
| GW-31 | `323e93c85e44d13d73d64a496c041f3d2d67bc3b` |
| GW-32 | `c2fd2b8079b8a30c8295cbed1095a7f6f3b43139` |
| GW-33 | `b5c8a9efee827d4df766115b3e8f93b1885d1b20` |
| GW-34 | `2a29e9ffb6a5809ecccd400f1835bacfb588c555` |
| GW-37 | `b3f407b2a577008249ee438ed828bb2bf9dcd2c2` |
| GW-38 | `af9a0f3812b31ead6dd72375e9e44eee068f3248` |
| GW-39 | `591b3595ab9e058ac7b88a5bbe24a83d3d2a42c1` |
| GW-40 | `f6a04e80496372eba0291f021f17381b531f8a12` |
| GW-41 | `44a1049e550afc7e8f4a61837e972260d8ba7642` |
| GW-42 | `0f915525de0ad73f409ad619e4a61228eb5b66ee` |
| GW-43 | `c5d851e8bd7db4e49c78265ce6e43e613cd31f12` |

Uzupełniające E3: wszystkie 194 jawne przykłady, raport
2026-12-24-GW-E3-odbior-przykladow.md. Pięć drobnych korekt,
w tym explicite uzasadnienie rzędu macierzy w GW-24.
Poprzedni pełny produkcyjny odbiór 51614730615 (scope,
structural-audit, full-book-pdf i Reader figures PASS) dotyczył
commitu e4a50d5ee5ba60f6a1598c73c518604eb7d3dc67, przed tymi
pięcioma korektami. Końcowy lokalny skład po delcie: 426 stron,
bez ostrzeżeń; powtórny produkcyjny odbiór na nowym blobie.
