# ALG — konsolidacja globalna, partia C (07.12.2026)

Migawka wyjściowa b3d174acb2908de7cd0641cb54938f701785c5da. Domknięcie kolejki zmian w aktywnych źródłach ALG-16/19/20/22/23 z raportów implicit-dependencies-03–05 i global-consolidation-01–02. Bez nowych przykładów, twierdzeń ani rysunków, bez ponawiania odbioru niezmienionego zakresu.

## Rozliczenie zmian

- ALG-16: ga:lem:proj-coherent-graded-presentation oraz ga:lem:proj-hilbert-global-sections — dokładny odsyłacz do rachunku skręceń ALG-14, osobno wymiar zero. Ga:lem:proj-zero-regular-generation — jawne odsyłacze do znikania afinicznego, porównania dla skończonego pokrycia acyklicznego i płaskiej zmiany bazy z hipotezami. Nie zmieniono dowodu ściągalności kompleksu Koszula poza punktem ani nie założono regularności ciągu na dowolnym snopie F.
- ALG-19: ga:thm:abelian-multiplication-degree — porównanie kompleksów Čecha dla morfizmu afinicznego oraz dokładne odsyłacze do wzoru projekcji i wyższych obrazów prostych. Przykład po ga:thm:abelian-picard-tangent — acykliczność dotyczy addytywnego snopa O, nie multiplikatywnego O^×. Ga:thm:abelian-ample-isogeny — płaska zmiana bazy i wzór projekcji z właściwymi hipotezami; cytowany fakt o gładkości redukcji schematów grupowych nad ciałem doskonałym pozostaje zewnętrzny. Ga:thm:abelian-poincare-reducibility — wymiar włókna generycznego z addytywności stopnia przestępności w wieży oraz wymiaru algebry skończonego typu; wszystkie włókna geometryczne mają jednakowy wymiar dzięki translacjom jądra. Zweryfikowano niezależnie treść Stacks Project, lematów 10.116.1 (https://stacks.math.columbia.edu/tag/00P0) oraz 37.30.1 (https://stacks.math.columbia.edu/tag/05F7); drugi wymaga nierozkładalnej podstawy i morfizmu skończonego typu, co tutaj zachodzi. Ga:thm:abelian-riemann-projectivity — dokładne odsyłacze do Chowa, GAGA i algebraiczności odwzorowań holomorficznych między odmianami rzutowymi z ALG-09.
- ALG-20: dwie zapowiedzi o długości słowa i domknięciach komórek Schuberta przeniesiono poza proof. Zachowano obie etykiety docelowe i treść dowodów; zapowiedzi nie stanowią przesłanek.
- ALG-22: ga:thm:cotangent-lci — odsyłacz porównawczy do kryterium Koszula ALG-17 tylko dla lokalnego pierścienia noetherowskiego i ciągu w ideale maksymalnym; ogólny przypadek zachowuje cytowany wynik 062F.
- ALG-23: ga:thm:quot-tangent — odsyłacz do warunku 3 kryterium płaskości nad liczbami dualnymi z ALG-18 bez wymagania skończonego generowania modułu; zachowano argument i konwencję znaku.

## Bloby

| ALG | stary blob | nowy blob | podstawienia | etykiety | proof |
|---|---|---|---:|---:|---:|
|16|dc14571568f68eaf7cb476fddb7463d1d2bb7f9c|9a550408185710ac8361c158683d2cd7cbcfe3c4|4|73|34|
|19|1fd41293caa8024a513e6275efa6aa979bbc5403|de1fe2554133c555c0bf86ab751fa3e0f874cf98|8|111|53|
|20|858838fd5b94ac132e5f94320e3febdce69ae0d0|fc65b9d0f923fb72920b8bca571918910ebe99da|2|259|141|
|22|e513060d806b2b731f23e4a2ca8658f6581d613b|eadcf2bc22b3cd529554f3e3d3ebe99c9d060a31|1|57|29|
|23|bcbb12e7656ac543d3b5fd7438b95c4e4c6c7637|d2d1ce5a8eb8edcaa580bc49705aad5d025a5bc9|1|30|13|

16 jednoznacznych podstawień. Sekwencje etykiet i środowisk identyczne przed/po. Na migawce b0e4a6a7c7dee1579d6c12b22a2abcf05b549c3e sprawdzono 15 różnych celów odsyłaczy (13 kwalifikowanych, 2 lokalne zapowiedzi); wszystkie występują dokładnie raz w odpowiednich źródłach. Zachowano 530 etykiet i 270 bloków proof. Skan pięciu źródeł: brak form tensorowanie. Nie jest to uruchomienie resolvera ani pełny odbiór matematyczny.

Po A+B+C zmodyfikowano 17/25 różnych rozdziałów (ALG-01,04–10,12,16,17,19–24), 8 rozdziałów bez zmian własnego źródła. Nie sumować powtórnie etykiet ALG-16/22 z partii A. Historyczne E3/DG-01 zachowano; aktualnych blobów nie zatwierdzono bez rewalidacji. Zamknięto zaplanowaną kolejkę korekt aktywnego TeX w trzech partiach, nie całą kontrolę globalną.

Następnie: uzgodnić aktualne bloby 25 rozdziałów i wspólny graf jawnych odsyłaczy oraz potwierdzonych niejawnych przesłanek (z plikami współdzielonymi), rozliczyć historyczne różnice zależności, aliasy KAT/CAT i migrację TG-02, synchronizację monolitów/fixture oraz manifestów; rewalidacja tylko zmienionych jednostek i dotkniętych zależności, CI i wizualny odbiór trzech tomów. Nie deklarować globalnego PASS przed tymi kontrolami.
