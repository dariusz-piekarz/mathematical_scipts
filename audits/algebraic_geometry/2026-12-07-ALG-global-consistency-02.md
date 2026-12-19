# ALG — globalny audyt spójności, partia 02 (07.12.2026)

Zakres ALG-06–10, migawka 2c7a19fa671be95dec8f61e8fc2c0cddd533185f. Kontrola integracji po lokalnych odbiorach, bez ponawiania E3 i DG-01. Pięć blobów zgodnych z obydwoma rejestrami i raportem 00-06-10-formal-acceptance.

| ALG | Etykiety własne | Zwykłe odsyłacze | atlasref | proof |
|---|---:|---:|---:|---:|
|06|35|5|3|13|
|07|48|14|3|14|
|08|40|8|3|12|
|09|30|9|5|14|
|10|27|16|7|16|
|Razem|180|52|21|69|

Trzy współdzielone źródła: rozdmuchanie_punktu_normalna.tex, rozdmuchanie_punktu_kohomologia.tex, slabe_twierdzenie_lefschetza.tex, zawierają po dwie etykiety, razem sześć. Wszystkie 52 zwykłe odsyłacze mają rzeczywiste cele: także ch:ga5-rozdmuchania, ch:pierscienie, ch:krzywe-snopy oraz dwie etykiety w źródłach wspólnych (tw:ga10-weak i thm:xvii-blowup). Brak duplikatów etykiet w sprawdzonym zbiorze ALG-00,04–10 i trzech plikach wspólnych. 21 wystąpień atlasref, 18 różnych celów, wszystkie potwierdzone dokładnie raz w aktualnych źródłach TOP-09,11,23,25,28, KAT-04,13 i AA-21. Wszystkie kwalifikatory wskazują właściwego właściciela; AA-21::aa:tw:transcendence-degree jest już aktualny po migracji. To kontrola statyczna, nie wykonanie resolvera.

## Zależności i cykliczność

28 wystąpień zwykłych/kwalifikowanych ref wewnątrz bloków proof, wszystkie cele w sprawdzonych źródłach. Pomocniczy graf z rozpoznawaniem granic środowisk nie wykazuje wieloelementowych cykli. Jedno samoodwołanie tw:ga6-27-lines występuje w opcjonalnym tytule własnego dowodu (nie przesłanka). Krawędzie między ALG-06–10 prowadzą do wcześniejszych rozdziałów: 07→06, 08→06,07, 09→06, 10→06,09.
ALG-07: odsyłacz wprzód do sec:ga7-chern w dowodzie identyfikacji przecięcia z pierwszą klasą Cherna. Właściwa definicja def:ga7-c1 występuje później, a jej uzasadnienie nie korzysta z tego dowodu. Brak cyklu w tym łańcuchu, ale kolejność definicji wymaga lokalnej korekty: odwołać się do wcześniejszego opisu stopnia i jawnie rozdzielić przyjęte twierdzenie porównawcze od definicji, lub przenieść potrzebną definicję przed zastosowanie, zachowując etykietę i pozostałe zależności. Nie nadawać odbioru zmianom przed ich wykonaniem.
ALG-09↔KAT-04: przykład naturalności GAGA korzysta z tw:ga9-gaga, wynik jawnie przyjęty zewnętrznie; odsyłacz powrotny umieszczono po twierdzeniu jako porównanie. ALG-09/10↔TOP-28: odsyłacze do silnego twierdzenia Lefschetza i twierdzenia Hodge'a o indeksie prowadzą do różnych ujęć; odczytano obie strony. TOP-28 odsyła do ALG-09 przed deklaracją wersji wymiernej i rzeczywistej oraz do ALG-10 przed deklaracją sygnatury na H². ALG-09 przyjmuje wynik Kählerowski, ALG-10 przyjmuje twierdzenie o indeksie dla N¹; nie wyprowadzają ich z odsyłających uwag. Wspólne pliki słabego twierdzenia Lefschetza i rozdmuchania zapobiegają rozbieżnościom treści, nie są odrębnymi dowodami. Nie wykryto cyklu w sprawdzonych jawnych łańcuchach. Kontrola niejawnych zależności i pełna identyfikacja właścicieli nadal otwarte.

## Kolejka poprawek zbiorczych

- ALG-06,07,08,10: 24 wystąpienia form obszerny/obszerność dotyczących ample (odpowiednio 10,5,4,5); ujednolicić do obfity/obfitość, zgodnie z ga:def:proj-ample w ALG-16. W ALG-06 dodać precyzyjny odsyłacz do definicji i kryteriów, zachowując lokalne przypomnienie. 
- ALG-09,10: 12 wystąpień twarde Lefschetza (3,9), ujednolicić do silne twierdzenie Lefschetza z właściwą fleksją, zgodnie z TOP-28 i opisem odsyłacza.
- ALG-06–09: 11 form projektowy/projektowa (3,1,2,5) w znaczeniu projective, stosować rzutowy; 7 form pullback (2,3,2) ujednolicić kontekstowo do cofnięcia lub przeciwobrazu. W ALG-09 tytuł Holomorficzne odwzorowania projektowe są algebraiczne poprawić semantycznie na odwzorowania holomorficzne między odmianami rzutowymi, zgodnie z hipotezą. Zachować identyfikatory.
- ALG-07: rozliczyć kolejność definicji c_1 opisaną powyżej. ALG-10: jawny odsyłacz do pełnego rachunku łańcuchów Lefschetza w TOP-28 zamiast nieokreślonej wzmianki o sl_2; sprawdzić stosowalność. Są to zadania integracyjne, nie ponowny pełny audyt.
- Zachować nierozliczoną korektę ALG-01 AA-21→TG-02 z partii 01. Zbiorcze poprawki obejmą aktywny TeX, historyczny monolit tam, gdzie jest synchronizowany, manifest, odpowiednie testy oraz rewalidację rejestrów i PDF na końcowych blobach. Nie wykonano jeszcze zmian TeX.

Stan pierwszej kontroli statycznej i jawnych zależności: 11/25 rozdziałów. E3/DG-01 25/25 na niezmienionych źródłach. Następna partia ALG-11–16. Pełny resolver, niejawne zależności, duplikaty, zbiorcze korekty, końcowe CI i PDF pozostają otwarte.
