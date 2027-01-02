# ALG — konsolidacja globalna, partia B (07.12.2026)

Migawka wyjściowa 817bbe478531304b75158c873ba11d7b6de2e711. Kontynuacja kolejki z ALG-global-consolidation-01. Zmiany w aktywnych źródłach tomu I, bez dodawania nowego materiału, przykładów i rysunków, bez ponawiania odbioru niezmienionego zakresu. Przed zapisem kontrolowano zgodność blobu z poprzednim audytem oraz jednoznaczność podstawień. Zmiany ALG-07–10 mają charakter integracyjny/merytoryczny, nie tylko typograficzny; odbiór zmienionych jednostek 2+1 pozostaje otwarty.

## Zmiany

- ALG-01: kanoniczny kwalifikator i widoczny opis TG-02::aa:def:algebraic-closure oraz nazwa Teoria Galois; historycznego aliasu nie usuwano. Nadal sprawdzić synchronizację monolitu i fixture resolvera.
- ALG-04: wykaz przyjmowanych wyników ALG-14 (acykliczność afiniczna i wiotkich snopów, porównanie Čecha, skończoność kohomologii, ogólna dualność Serre'a jako wynik cytowany); jawne zastrzeżenie niesamodzielności dowodowej tomu I w tym zakresie. Nie powielano dowodów tomu II.
- ALG-05: schematy rzutowe.
- ALG-06: skorygowano zapowiedź ALG-07 — porównanie formy przecięć z przyjętym iloczynem Chowa zamiast obietnicy pełnej konstrukcji; definicja i kryteria obfitości ALG-16, rachunek skręceń ALG-14 przy K3; terminologia obfity, rzutowy, cofnięcie.
- ALG-07: st:ga7-divisor-degree korzysta z uprzednio przyjętej formy przecięć i jawnego twierdzenia porównawczego dla iloczynu Chowa. Nie używa pierwszej klasy Cherna przed jej definicją. W tw:ga7-rr-surfaces dla dużego m globalne generowanie O(D+(m-1)H) z trzeciego kryterium obfitości ALG-16 i iloczyn tensorowy z bardzo obfitą O(H) dają bardzo obfity D+mH. Drugie kryterium daje bardzo obfite mH; dopiero potem stosuje się twierdzenie Bertiniego. Terminologia.
- ALG-08: w tw:ga8-negative-implies-minusone arytmetyczna adjunkcja wynika z RR powierzchni i dokładnego ciągu dla efektywnego dzielnika Cartiera C. Rachunek chi(O_C)=chi(O_S)-chi(O_S(-C))=-(C²+K_S·C)/2. W dowodzie niezmienniczości plurigenera zastosowano dokładne odsyłacze do kryterium regularności funkcji wymiernych na schemacie normalnym ALG-15 oraz wzoru projekcji dla snopa odwracalnego ALG-13. Terminologia.
- ALG-09: iniekcja snopa ideałów w dowodzie Chowa wynika z równoważności kategorii abelowych GAGA; dokładny odsyłacz do generowania Serre'a, jawne przyjęcie twierdzenia porównawczego dla właściwego morfizmu o izomorficznej analityfikacji. W kryterium całkowitej klasy Kählerowskiej najpierw użyto analitycznego ciągu wykładniczego i rzutowania na H^{0,2}, bez GAGA i rzutowości; lemat ∂∂bar i zmiana metryki przez e^{-u} dają dodatnią formę Cherna. Znak sprawdzony z wcześniejszą konwencją c_1(L,h)=-(i/2π)∂∂bar log||e||²_h. Dopiero Kodaira daje rzutowość. Terminologia.
- ALG-10: jawne zanurzenie Veronese'a stopnia d przed zastosowaniem słabego twierdzenia Lefschetza; bezpośredni dowód sumy prostej H^k=P^k⊕LH^{k-2} i indukcji, wraz z przypadkami k=0,1 i dokładnymi odsyłaczami do TOP-28. Nie zakłada się ortogonalności. Dla ograniczenia liczby Picarda wykazano obie implikacje zgodności jąder c_1 i równoważności numerycznej: zgodność przecięć z kohomologią oraz ujemna określoność na pierwotnych rzeczywistych klasach (1,1) z relacji Hodge'a–Riemanna. Dodano jawne porównanie algebraicznych i topologicznych klas Cherna oraz odsyłacz do rachunku skręceń ALG-14; rozróżniono analityczną i algebraiczną wersję twierdzenia o klasach (1,1). Terminologia i doprecyzowanie indeksów sumy.

## Bloby

| ALG | stary blob | nowy blob | zachowane etykiety |
|---|---|---|---:|
|01|686bffdb8beaa1ced08cef374189c581b526ac1c|4ec44141b30fb14f5920038d2b1f2737068cef99|29|
|04|bebfb26b3b3c9c7e34d129acf941cee5b909ce5c|ae439f8c70f08db07b339bf94118b71202a7ca52|107|
|05|108d7c38ebff3e4a84143a40b49b400b7fd32e33|c275ddf97b469e7d9f60eec379bd8939d68a80e7|43|
|06|4e0abcf9bc487a7950e2aba5bd21159e9efaa84e|215f17ad2c6539d97fcbe3b325dc3b7c27dc4317|35|
|07|b9c46cf3fd26b9af5194869b6267a743efe25988|40e05404d3f68f90cf3baa5c56ca45fa6e854cea|48|
|08|ab5b4c396135769f512818d02391c2d7a56710dd|1458e32ba9242911759cd7031cba8c9a7a66eb47|40|
|09|22af6db45e40f72c067de7dd5e5d0f335253c3a6|7b2528bb14f5f3323b11ec15cc3d6b3400b56530|30|
|10|07ee012474e7bd7b0e30ef85736abfd7f6b13e67|cb117df265f6fb4220d9d243ee8e692b08ec3fbf|27|

Zachowano wszystkie 359 etykiet. Kontrola sekwencji środowisk LaTeX przy podstawieniach PASS. Skan ośmiu zmienionych źródeł na 26e360d052059fce97bcd95482293be312489dee: brak form obszerny, projektowy, pullback i twarde w badanej prozie. Ostatnia korekta ALG-10 dotyczy indeksów i składni zdania, nie zmienia tej kontroli. 15 różnych celów odsyłaczy (w tym TG-02 i TOP-28) odnaleziono dokładnie raz w odpowiednich aktywnych źródłach. To kontrola statyczna, nie wykonanie resolvera.

Po partiach A i B zmodyfikowano 14 różnych rozdziałów, łącznie 811 zachowanych etykiet. 11/25 własnych źródeł pozostaje bez zmian względem początkowych odbiorów, wpływ zmian w zależnościach do rozliczenia. Nie zmieniano rejestrów na nowe bloby bez odbioru. Nie przeprowadzano jeszcze stabilizacji po tych zmianach, synchronizacji historycznych monolitów i manifestów, kompilacji, pełnego resolvera ani PDF.

Następnie: pozostałe dokładne odsyłacze ALG-16/19/22/23 i decyzja o informacyjnych zapowiedziach ALG-20; rozliczenie aliasów, pełnego grafu i historycznych różnic; synchronizacja manifestów/monolitów zgodnie z narzędziami, rewalidacja zmienionych jednostek (bez ponownego audytu niezmienionych), CI i wizualny odbiór trzech tomów.
