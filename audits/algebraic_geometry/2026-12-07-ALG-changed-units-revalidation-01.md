# ALG — rewalidacja zmienionych jednostek, odczyt różnic 01 (07.12.2026)

Podstawa porównania: dec1401660188dfc4ea382140fb359efc052b428 → 7010785786f0f89dfe8a36facba3d148758cc820. Odczytano AGENTS.md §5.1, plan, raporty konsolidacji A–D oraz pełne patche 17 aktywnych źródeł ALG (92 bloki diff, +359/-192 wierszy). Dodatkowo odczytano kontekst źródłowy ALG-06:982–1010, ALG-07:810–925, ALG-10:638–688, ALG-19:2080–2140, ALG-21:3990–4052, ALG-23:70–135. Na głowie 5f477bcf03a5bf1d2b4ebb8fd3382dc9eac7d622 jedyną zmianą po migawce jest raport DA-06; źródła ALG niezmienione.

## Rozliczenie zmian

| ALG | bloki | ocena pierwszego odczytu różnic |
|---|---:|---|
|01|1|Zmiana kwalifikatora AA-21→TG-02 oraz opisu informacyjnego; alias tego samego wyniku rozliczony w poprzednim audycie zewnętrznym. Bez zmiany dowodu. Resolver nadal otwarty.|
|04|1|Jawne przyjęcie przesłanek z ALG-14: wiotkość, skończoność i dualność Serre'a; bez dodawania argumentu odwrotnego. Do lokalnego odbioru zależności.|
|05|1|Wyłącznie terminologia rzutowy; bez zmiany matematyki.|
|06|12|Zapowiedź porównania z iloczynem Chowa zamiast pełnej konstrukcji, odsyłacze obfitości, rachunek skręceń dla K3. Dwa skrajne wyrazy długiego ciągu znikają w stopniach 1 i 2 na P³; wnioski i rachunki przykładów zachowane.|
|07|7|Stopień na normalizacji oparty na przyjętym twierdzeniu porównawczym i formie przecięć ALG-06; bez przedwczesnego c_1. W RR dla spójnej gładkiej powierzchni nad ciałem algebraicznie domkniętym char. 0 zastosowanie kryterium obfitości oraz iloczynu wiązki bardzo obfitej z globalnie generowaną poprzedza Bertiniego. Q(D±C)=Q(D) i Q(0)=0.|
|08|7|Adjunkcja: RR dla -C daje różnicę charakterystyk równą -(C²+K·C)/2. Normalność umożliwia przedłużenie przez punkt kowymiaru dwa, wzór projekcji dotyczy snopa odwracalnego; rachunki przykładów niezmienione.|
|09|9|Równoważność kategorii abelowych zachowuje i odzwierciedla monomorfizmy; projekcja grafu właściwa. Analityczny ciąg wykładniczy i rzut na H^{0,2} poprzedzają Kodairę, bez GAGA. Znak korekty metryki h→e^{-u}h daje przyrost formy Cherna (i/2π)∂∂bar u.|
|10|12|Veronese stopnia d zamienia równanie F na przekrój hiperpłaszczyznowy. W rozkładzie Lefschetza dla k≥2 izomorfizm L^{n-k+2} na H^{k-2} daje istnienie i jednoznaczność β oraz trywialne przecięcie składników; k=0,1 rozliczone osobno. W ograniczeniu liczby Picarda numeryczna trywialność daje D·H=D²=0, a ujemna określoność na pierwotnych rzeczywistych klasach (1,1) daje c_1(D)=0; implikacja odwrotna z porównania klas cykli.|
|12|6|Wyłącznie zamiany terminologiczne dotyczące iloczynu tensorowego; identyczne moduły, mapy, iniekcje i rachunek kontrprzykładu płaskości.|
|16|8|Rachunek skręceń z rozróżnieniem n=0, acykliczne pokrycie standardowe, płaska zmiana bazy i wierna płaskość rozszerzenia ciała. Lokalna homotopia Koszula poza punktem nie wymaga płaskości F.|
|17|2|Wyłącznie terminologia iloczynu tensorowego w dowodach Koszula i Tor.|
|19|5|Wzór projekcji, porównanie Čecha dla afinicznego morfizmu, acykliczność addytywnego O (nie O^×), płaska zmiana bazy nad ciałem. W redukowalności Poincarégo surjektywność v wynika z izogenii v∘i; włókna geometryczne są translacjami jądra, wymiar generyczny wynika ze stopnia przestępności. Zewnętrzne tagi 00P0/05F7 rozliczone w konsolidacji C.|
|20|2|Przeniesiono dwie zapowiedzi za koniec proof. Pozostałe kroki argumentacji i etykiety zachowane; zapowiedzi nie stanowią przesłanek.|
|21|2|Cofnięcia charakterów kontrawariantne. Zmieniony odsyłacz do tw:dim-trdeg stosuje się do skończenie generowanej dziedziny k[S_σ] nad nieskończonym k algebraicznie domkniętym. Ograniczenie wymiaru lokalnego przez globalny pozostaje poprawne.|
|22|11|Terminologia i odsyłacz porównawczy Koszula tylko w lokalnym noetherowskim przypadku; wynik ogólny nadal cytowany (062F). Bez zmiany stopni, znaków lub rachunku Tor.|
|23|1|Doprecyzowanie odsyłacza do warunku 3 płaskości nad liczbami dualnymi; izomorfizm przez mnożenie przez ε i argument pozostają bez zmian.|
|24|5|Terminologia, doprecyzowanie statusu konstrukcji Quot, odwrócenie iloczynu tensorowego z wiązką przez jej odwrotność. Nie zmieniono równości ani działania grupy.|

## Status i granice odbioru

- Pierwszy odczyt różnic: 17/17 rozdziałów, 92/92 bloków. Nie stwierdzono koniecznej korekty w sprawdzonych różnicach.
- ALG-05/12/17: zmiany językowe; ALG-20: wyłącznie przeniesienie informacyjnych zapowiedzi; ALG-01: migracja informacyjnego odsyłacza z zachowanym aliasem. W tych pięciu przypadkach nie ma podstawy do powtórzenia audytu matematycznego całego rozdziału. Końcowa zgodność techniczna i rejestrów pozostaje otwarta.
- ALG-04/06–10/16/19/21–24 (12 rozdziałów): wymagają celowanego odbioru pełnych dotkniętych jednostek i istotnych przesłanek. Nie zaliczamy odczytu diff jako kompletnej pierwszej stabilizacji 2+1; rozróżnić w kolejnym odczycie czyste doprecyzowania od zmian istotnych.
- Zachować wcześniejsze odbiory niezmienionych przykładów, nie przeliczać ich od podstaw. Jeżeli zmieniona przesłanka wpływa na przykład, ocenić jedynie to zastosowanie.
- Osiem pozostałych własnych źródeł bez zmian względem migawki wyjściowej; historyczną rewalidację zależności 19/19 par i 32/32 wpisów wykorzystać, a nie wykonywać ponownie.
- TeX, rejestry E3/DG-01 i manifesty niezmienione. Nie nadano nowych formalnych statusów. Test wykonawczy resolvera, synchronizacja monolitów/fixture, końcowe CI i PDF nadal otwarte.

Następnie: pełny celowany odczyt zmienionych jednostek ALG-04/06–10, priorytetowo ALG-07–10, z kontrolą treści i hipotez kanonicznych przesłanek. Potem ALG-16/19/21–24; niezależne dalsze odczyty tylko istotnie zmienionego zakresu.
