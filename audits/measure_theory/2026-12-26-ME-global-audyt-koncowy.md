# Teoria miary — końcowy audyt matematyczny, DG-01 i standardów

22 rozdziały i dwa suplementy. Odbiory rozdziałów
opisano w indywidualnych audytach naprawczych z 26 XII,
związanych z dokładnymi blobami źródeł. 21 rozdziałów
odebrano także technicznie przed niniejszym krokiem;
ME-22 przeszedł audyt matematyczny i standardów,
pełny odbiór produkcyjny oczekuje.

## Spójność i kontrola zależności

Zachowano wszystkie etykiety twierdzeń i strukturę
22 rozdziałów. Inwentaryzacja aktywnych źródeł:
168 twierdzeń, 43 lematy, 52 wnioski, 68 definicji,
270 środowisk dowodu, 130 przykładów i 91 uwag,
896 wystąpień całek, 508 etykiet, 720 odsyłaczy
(w tym 93 kwalifikowane do 75 różnych celów).
Wszystkie 627 wewnętrznych odsyłaczy w rzeczywistych
źródłach ME, wszystkie 93 kwalifikowane w dokładnych
rozdziałach biblioteki rozwiązywalne; 0 duplikatów etykiet.
Każdy z 896 zapisów całki ma jawny dolny indeks
dziedziny lub granic. Nie dodano założeń o zupełności
ani sigma-skończoności tam, gdzie dowody ich nie używają.
Przejrzano spójność: konstrukcja miary i całki przed
twierdzeniami granicznymi, rozkład Hahna/Jordana przed
rozkładem Lebesgue'a, ten ostatni niezależny od RN,
regularność przed twierdzeniem reprezentacyjnym,
twierdzenie reprezentacyjne przed zwartością Prochorowa.
Globalny test zależności dowodów nadal wykazuje jedynie
jawny odsyłacz ME-07 do późniejszego ME-08 informujący,
że nie korzystamy z późniejszego wyniku; brak cykli
dowodowych wykrytych przez analizę odsyłaczy.

### Korekty wyłącznie redakcyjne ME-14 i ME-15

ME-14: 540beb4a8938135903d672e4bb762311c750c76c
-> 352c6ee2ac2642cc234614baeca3f0ff19c360ff.
ME-15: f3eb488c047947ffc3f3ecd1634645ef23c02cd2
-> 06bb7f582469699f3f9ebc78c329472004a6a800.
Skrócono wyłącznie końcowe powtórzeniowe podsumowania
do akapitów tekstowych, usunięto wcześniejsze
enlargethispage, nie zmieniono żadnej definicji,
twierdzenia, dowodu, przykładu, etykiety ani wzoru
w części merytorycznej. Porównano dokładne diffy.
W ME-14 ostatnia strona zawiera teraz właściwy przykład
i krótki akapit, a w ME-15 usunięto osobną stronę
z kilkoma liniami. Ponownie zweryfikowano zależności
ME-15,16,17,18,20,21,22 dotyczące ME-14 i ME-15:
odwołują się do niezmienionych twierdzeń i ich
założeń, które nie uległy zmianie. Nie powtarzano
audytu niezmienionych dowodów tylko z powodu składu.
Odbiór końcowych blobów ME-14/15 wymaga produkcyjnego CI.

## Standardy i techniczna kontrola lokalna

R3/S3/E3/DG-01: kontrola spójnej notacji, widocznych
nazw i języka matematycznego, funkcji charakterystycznych,
premiary, koskończoności, sum rozłącznych, integralnej
notacji i dziedzin; 0 nierozwiązanych wyników standardów
na 339 kandydatów w repozytorium. 319/319 trwałych
regresji ME/GMT PASS w 17.286 s; testy ścisłego
indeksu i rejestracji odsyłaczy zachowane. Główna
wersja PDF z tytułem, spisem treści, wykazem oznaczeń,
22 rozdziałami i indeksem, 220 stron lokalnie.
Preflight 331 celów indeksu, 1190 linków, 210 zakładek,
0 błędów. Render wszystkich 220 stron: brak pustych
stron i bloków tekstu wychodzących poza format strony.
Obejrzano pierwszą i ostatnią stronę każdego rozdziału,
wszystkie strony poprawionego ME-22 oraz końcówki ME-14/15.
Log bez overfull, undefined references, multiply defined.
Nie jest to produkcyjny PDF; pełny odbiór nastąpi po
sprawdzeniu artefaktu i CI dokładnego drzewa końcowego.
