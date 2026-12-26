# ALG — globalny audyt spójności, partia 04 (07.12.2026)

Zakres ALG-17–20, migawka 20ee6be502fc5d398453ecabb1bb57de81ca1040. Bez ponawiania E3 i DG-01; bloby czterech źródeł zgodne z raportem ALG-15-21-registry-reconciliation.

| ALG | Etykiety | Zwykłe ref | atlasref | proof | Ref w proof |
|---|---:|---:|---:|---:|---:|
|17|121|117|29|70|107|
|18|66|33|28|34|37|
|19|111|46|16|53|42|
|20|259|241|16|141|197|
|Razem|557|437|89|298|383|

Skan wszystkich czterech pełnych źródeł (ALG-20: 36 sekcji). Wszystkie 437 zwykłych odsyłaczy mają lokalne cele; wszystkie 89 kwalifikowanych wystąpień (70 różnych zapisów celów) mają etykiety w odpowiednich źródłach ALG, AA, CAT/KAT i LIE. W ALG-18 występują trzy różne cele z prefiksem KAT-24 zamiast CAT-24; zgodność etykiet w źródle teorii kategorii potwierdzona, rozstrzygnięcie aliasu i ujednolicenie prefiksu w końcowym resolverze. Brak duplikatów etykiet w czterech źródłach. Pomocniczy graf jawnych zależności w proof ma 189 rozpoznanych wierzchołków źródłowych; brak cykli i samoodwołań. Nie jest to pełny graf zależności niejawnych ani ponowna kontrola poprawności matematycznej 298 dowodów.

## Integracja

- ALG-17: jawne zależności od wcześniejszej geometrii lokalnej (ALG-03,04,15,16), algebry przemiennej AA-12,13,14,23 oraz algebry homologicznej CAT-23,24. W szczególności rachunek kompleksu Koszula korzysta z wcześniejszej teorii, a nie z późniejszych zastosowań ALG-18.
- ALG-18: płaskie rodziny korzystają z ALG-12,14,16; konstrukcje Reesa i regularnych zanurzeń odwołują się do ALG-17. Wszystkie pięć różnych kwalifikowanych celów w ALG-17 potwierdzone. Dalsza teoria deformacji w ALG-22 do kontroli w następnej partii.
- ALG-19: grupa Picarda, obfitość, wielomian Hilberta i regularność korzystają z ALG-04,14–17. ALG-20 korzysta z wcześniejszej definicji odmiany abelowej i wyników o włóknach oraz przeszkodzie afiniczności w ALG-19.
- ALG-20: odsyłacze do ALG-12,16,17,19 i AA-03,17 oraz LIE-01,02 mają istniejące cele. Brak odsyłaczy powrotnych z odczytanych zewnętrznych rozdziałów do ALG-17–20. Sprawdzono dokładnie oba odsyłacze wprzód w proof: linia 11217 do ga:lem:alg-group-reduced-words-length (definicja celu na linii 12837) jest zapowiedzią identyfikacji długości, której bieżący dowód nie potrzebuje; linia 12680 do ga:thm:alg-group-partial-schubert-closure-general (linia 13179) zapowiada kryterium domknięć, już po uzyskaniu rozkładu na komórki. Oba są informacyjne; nie są przesłankami bieżących dowodów. Dla jasności można przenieść zapowiedzi poza proof, bez zmiany matematyki.

## Kolejka zbiorcza

- ALG-17: dwa wystąpienia formy tensorowaniu (linie 2515,4187); zastąpić opisem iloczynu tensorowego.
- ALG-18: sprawdzić KAT-24/CAT-24 w resolverze i ujednolicić kwalifikator/tekst odsyłacza, jeśli potrzebne.
- ALG-20: opcjonalne przeniesienie dwóch zapowiedzi poza proof. Zachować etykiety, rachunki i wszystkie wcześniejsze pozycje kolejki.

Pierwsza kontrola statyczna i jawnych zależności: 21/25 na badanej migawce. E3/DG-01 pozostają 25/25 według dotychczasowych odbiorów. TeX niezmieniony. Następnie ALG-21–24 (dłuższe rozdziały można dzielić przy kontroli niejawnej). Pełny graf niejawny, globalne duplikaty, resolver, poprawki zbiorcze oraz końcowe CI i PDF nadal otwarte.
