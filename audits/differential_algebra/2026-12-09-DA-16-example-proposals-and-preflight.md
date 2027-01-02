# DA-16 — propozycje przykładów, rozliczenie pokrycia teorii i wstępny preflight

2026-12-09. Aktualny szkic `802f57a78ffbad94f51fadbb774472b01feaa982`, bez przykładów. Odczyt planu, AGENTS, standardów, wskazanych zależności i rejestrów; teoria 2+1 zachowana z raportu sceptycznego. Nie ponawiano odczytów teorii. Wcześniejszy przegląd materiałowy proponował dwa przykłady; poniżej doprecyzowanie do uzgodnienia z użytkownikiem, NIE nowy materiał w TeX i NIE formalny odbiór przykładów.

## Wspólne ramy proponowanych przykładów

Niech (F,δ) będzie różniczkowo domkniętym ciałem charakterystyki zero z jedną derywacją, C=ker δ. Istnieje t∈F z δt=1 (równanie ma rozwiązanie w F(s) dla zmiennej przestępnej s i przedłużenia δs=1). W szczególności t≠0. Niech x będzie przestępny nad F, K=F(x). Na K ustalamy D_0=d/dx, D_0|_F=0, D_1|_F=δ, D_1x=0. Przedłużenia na funkcje wymierne przez reguły iloczynu i ilorazu; komutator jest derywacją zerującą się na F i x. K^{D_0}=F: dla względnie pierwszych p,q∈F[x], q≠0, z p'q=pq' wynika dla p≠0 dzielenie p|p', q|q', więc oba są stałe (char 0); przypadek p=0 bezpośrednio. K^Δ=C.

## P1 — właściwa grupa PPV gęsta Zariskiego, D_0 y=t y

Miejsce: koniec sekcji 4, po porównaniu PV/PPV. Cel: rzeczywisty przykład różnicy grup, a nie tylko możliwość abstrakcyjna.

- Układ jest w pełni całkowalny: A_0=t, A_1=x, D_0 A_1=D_1 A_0=1; komutator macierzy skalarnych znika.
- Z twierdzenia PPV istnieje E/K i u≠0 z D_0u=tu. D_0(D_1u/u)=1, zatem a=D_1u/u-x∈F. Różniczkowe domknięcie F daje c∈F^× z δc=-ac, ponieważ równanie ma niezerowe rozwiązanie w F(w) dla w przestępnego i δw=-aw. Po zmianie v=uc mamy D_0v=tv, D_1v=xv. E=K(v), bo zwykłe ciało generowane przez v zachowuje obie derywacje i zawiera u.
- v jest przestępny nad K. Gdyby był algebraiczny, dla d=[K(v):K] norma N(v)∈K^× spełniałaby D_0 N(v)/N(v)=dt (DA-01, aa:tw:differential-trace-norm). Dla R∈F(x)^× logarytmiczna pochodna R'/R=p'/p-q'/q ma przy x=∞ rząd co najmniej 1 w zmiennej 1/x, zatem nie może być niezerową stałą dt. Sprzeczność.
- Każde b∈F^× definiuje automorfizm K(v) nad K przez v↦bv (odwrotność v↦b^{-1}v), komutujący z D_0; każdy taki automorfizm ma tę postać z reprezentacji PV. Komutowanie także z D_1 zachodzi dokładnie gdy δb=0 (na generatorze v, a potem na całym ciele).
- Grupa PV=F^×, PPV=C^×. Właściwość: t∈F^×, δt=1. Gęstość Zariskiego: C^× nieskończone w charakterystyce zero; niezerowy wielomian w jednej zmiennej nad F ma skończenie wiele pierwiastków. W PPV dochodzi równanie δb=0, niewidoczne dla klasycznej topologii.
- Dodatkowy walor: pełna całkowalność z niezerowym A_1; ilustruje też kryterium grup stałych z sekcji 5. Bez potrzeby wstawiania trzeciego, zbliżonego przykładu.

## P2 — przeszkoda pełnej całkowalności, D_0 y=(t/x)y

Miejsce: koniec sekcji 5. Cel: kontrast do P1, brak pełnej całkowalności nawet dla n=1.

- Hipotezy jak wyżej. Wymagany współczynnik b=A_1∈F(x) musiałby spełniać D_0 b=D_1(t/x)=1/x, ponieważ skalarne macierze komutują.
- Dla dowolnego b∈F(x) rozwinięcie formalne w F((x)) w punkcie x=0 istnieje: po wyłączeniu potęgi x z mianownika pozostaje wielomian z niezerowym wyrazem stałym, odwracalny w F[[x]]. Współczynnik x^{-1} w D_0 b jest zerowy, bo jedynym potencjalnym składnikiem jest pochodna wyrazu stałego. W 1/x wynosi 1. Sprzeczność. Można rozpisać ten elementarny argument lokalnie bez nowego importu AZ.
- Z charakterystyki grup stałych grupa PPV tego układu nie jest sprzężona z podgrupą C^×; dla GL_1 sprzężenie jest identycznością. Nie trzeba obliczać pełnej grupy PPV, by uzyskać ten wniosek.
- Opcjonalne uzupełnienie w obrębie tego samego przykładu: dla u≠0 rozwiązania w E i z=D_1u/u mamy D_0z=1/x, więc z∉K; to nie wystarcza do dowodu z∉K(u), nie deklarować tej silniejszej tezy bez osobnego argumentu.

## Rozliczenie pokrycia teorii i wstępny preflight

- R3/S3: 17/17 grup teorii pokrytych osobno w raporcie sceptycznym; pierwsza i druga stabilizacja oraz sceptyczny odbiór zachowane. Zależności DA-01/02/05/12/14 5/5 zgodne, bez nowych źródeł koniecznych dla P1/P2. Nie nadawano formalnego DK-01 całemu przyszłemu rozdziałowi z przykładami.
- Aktywny entrypoint ma 15 inputów, manifest 15 rozdziałów, DA-16 pozostaje w drafts. Inwentaryzacja, M/E i rejestr kanoniczny nie zawierają aktywnej ścieżki DA-16. Workflow DA już kompiluje KAT, AA, TG, DA i RP reprezentacji (representation_theory); nie stwierdzono potrzeby nowego importu dla obecnych zależności.
- Po uzgodnieniu i 1+1 przykładów: porównać teorię blokowo, dodać rozdział 16, zaktualizować liczbę rozdziałów na okładce, katalog, manifest, wpisy oczekującej techniki w rejestrach i inwentaryzacji; zachować wcześniejsze wpisy. Wygenerować manifest na aktualnym źródle, odbiór niezależny CI/PDF i dopiero formalny awans.
- Pełny grep treści archiwów nadal nieukończony. Zweryfikowano celowane źródła DA-01/02/05/12/14, wcześniejszy raport własności; nie zgłasza się kompletnego braku duplikatów. Brak pełnego checkoutu, bez wykonawczych testów.
- TeX, aktywna książka, wspólne rejestry i CI bez zmian. DA-owner zachowany; routing globalny odrębny.
