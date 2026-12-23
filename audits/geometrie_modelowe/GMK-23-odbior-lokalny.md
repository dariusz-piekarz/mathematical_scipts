# GMK-23 — odbiór lokalny
Baza: 6869fb211f942a37ba9f04585edcb231c0ae6aec, draft/geometrie-modelowe.
Zakres: nowy rozdział 23, master 01–23, plan oraz uwaga użytkownika na początku GMK-21: Cayley to biholomorfizm standardowych struktur i izometria; izometria radialna do Kleina nie jest holomorficzna w zwykłych współrzędnych zespolonych, jest biholomorfizmem względem struktury przeniesionej. Reszta źródeł 01–22 bez zmian.
SHA256 GMK-23: 985fc2f7157c80cc9eca0ff0fe8367282b1ffd85cb55d3fb47242898daa85824.
SHA256 GMK-21 po uwadze: 9f3c0fc4e117bb9def612ce75f4e65a52456ce8454926d5e0a14e807186f1bff.

## Audyty naprawczy, E3/DG-01 i R3/S3
Dwa niezależne odczyty (matematyka oraz semantyka i kompletność) potwierdziły wszystkie główne twierdzenia. Dopisano dziedziny, jawne przeniesienie miary powierzchniowej przez izometrię i zmianę zmiennych, pierwsze wystąpienie P(E), rozróżnienie kątów sektorowych, styczność elipsy horocykla w Kleinie, niezmienność rodziny poziomic po zmianie izometrii, zbieżność zarówno euklidesową, jak i hiperboliczną dolnych łuków okręgów, zakres sferycznych równoleżników. Rachunki E3: 12000 konfiguracji (po 4000 dla okręgów w trzech modelach, poziomic horocykli i równań hipercykli); przykład p=1/2, r=log3 sprawdzony dokładnie, c=ρ=2/5, punkty 0 i 4/5. Próby nie zastępują dowodów.
- Definicje i okrąg w D/H/K: R3 PASS (równoważności, brak punktów brzegowych, poprawne algorytmy i przypadek p=0); S3 PASS (typy punktów, promień geodezyjny/euklidesowy i oba środki). E3 przykład wyliczony.
- Długość, pole, sektor: R3 PASS (izometria zachowuje pole przez wyznacznik i zmianę zmiennej, całkowanie, brzegi pola zero, porównanie sfery i płaszczyzny); S3 PASS (miara, lokalne współrzędne, zakresy promieni i sektorów).
- Horocykl: R3 PASS (granica Busemanna, niezmienność rodzin względem wyboru izometrii, równania okręgów i elips, dokładnie jeden punkt idealny); S3 PASS (funkcja, poziomica, kierunek idealny, współrzędne).
- Granica okręgów: R3 PASS (dolna część zbiega jednostajnie w dwóch metrykach na kompaktach osi x, górna oddala się), S3 PASS (h,T,r,y0 oraz typ zbieżności).
- Łuk horocykla: R3 PASS (całka na poziomej prostej, wzór 2 sinh(d/2) i ścisła nierówność odległości); S3 PASS (końce i metryka).
- Hipercykl: R3 PASS (skierowana odległość na obu stronach, równania H/D/K i elipsa, wyłączenie prostego kąta w D, wspólne końce idealne, stosunek długości łuku do odcinka rzutów, analog sferyczny z ograniczeniem); S3 PASS (prosta odniesienia, odległość, znak, zakresy).
- Zestawienie i ilustracje: R3/S3 PASS, dziewięć diagramów (w tym 3 krzywe w D oraz ich dokładne obrazy w K); naprawiona techniczna powtórzona etykieta figur okręgu.
- GMK-21: uwaga o strukturze zespolonej, zgodna z dowodami twierdzeń o Cayleyu i metryce Kleina; różnica między identycznością zbiorów a izometrią niekonforemną. Brak zmian dowodów.

## Odbiór techniczny
Reader: 23 dokumenty, 1124 jednostki, 368 etykiet, 312/312 odsyłaczy źródłowych, brak ostrzeżeń, duplikatów i brakujących celów. PDF: 223 strony, GMK-23 od s. 214, uwaga w GMK-21 na s. 195. 464 prawidłowe linki wewnętrzne, zero widocznych komend LaTeX, brak ostrzeżeń odsyłaczy i Overfull; jeden historyczny Underfull w GMK-07. Ogląd wszystkich nowych stron i zmienionej strony 195. Bez produkcyjnego CI i aktywacji na ITER6.
Następny: GMK-24 — hiperboloid i forma Minkowskiego.
