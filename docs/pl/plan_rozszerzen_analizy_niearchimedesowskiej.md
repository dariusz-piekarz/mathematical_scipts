# Rozszerzenia ANI po pełnym odbiorze ANI4

Zatwierdzona kolejność: najpierw zakończyć ANI3 (48 rozdziałów),
następnie ANI4 (56 rozdziałów) i dostarczyć pełne tomy.
Dariusz 1 I 2027, 00:40:20 CET polecił zaplanować rozszerzenia
po ANI4 i bezwyjątkowo stosować DG-01, S3, R3 i E3.
Dotyczą ciał Puiseux, Leviego-Civity, Hahna i Hardiego.
Obecny podział tomów pozostaje. Proponujemy **12 rozdziałów**
bez renumeracji i bez powielania istniejących kanonicznych dowodów:
ANI1-39–46, ANI2-43, ANI3-49–50, ANI4-57.

Przegląd aktualnego materiału: ITER6 95bb7da, aktualizacja planu
po ANI3-36. TCN-30–31 posiada konstrukcje, domknięcia, uzupełnienie
Puiseux przez LC i kontrprzykłady Artina–Schreiera w char. p.
ANI1-26–38, ANI2-30–42 są odebrane; ANI3-41–48 i ANI4-53–56
mają zatwierdzony zakres, ale jeszcze nie są odebrane.
DA-20–27 już posiada teorię Hardiego, Rosenlichta, par asymptotycznych,
różniczkowego Hensela, Liouville'a, derywacji szeregów i transszeregów.
Nie powtarzamy tych konstrukcji.

## ANI1 (+8, docelowo 46)

39. **Wielowymiarowy rachunek analityczny w ciele Puiseux i jego uzupełnieniu.**
    Wspólny etap P_N=k((t^(1/N))), algebry Gaussa wieloszeregów/polidysków,
    składanie, jakobian, lokalna odwrotność i funkcja uwikłana,
    układy równań z kontrolą wspólnego mianownika, zgodność etapów N|M.
    Dokładne warunki, gdy wynik opuszcza P. W dodatniej charakterystyce
    zwykłe pochodne a Hasse/Frobenius; nad doskonałym k Frobenius
    jest homeomorfizmem ze skalowaniem wartości v(x^p)=pv(x),
    lecz pochodna znika, a odwrotność nie ma skończonej pochodnej w zerze.
    Nie powtarzać TCN-30/31 ani twierdzenia Newtona–Puiseux.
40. **Zespolony rachunek analityczny w Levi-Civicie.**
    LC(C), moduł algebraiczny vs wartościowanie, mocne/słabe regularne
    rozwinięcia, zespolona pochodna i równania Cauchy'ego–Riemanna
    tylko we właściwych klasach; funkcje meromorficzne, izolowane
    osobliwości, Laurent, rząd zera/biegun, residuum. Kontrprzykład:
    f(0)=0, f(z)=t^(2v(z)) dla z≠0; w topologii wartościowania
    pochodna zerowa wszędzie, lecz nie lokalnie stała w 0 i nie
    silnie analityczna. Nie zakładać globalnej identyczności
    na dowolnych niespójnych zbiorach otwartych. Właścicielem całek jest ANI2-43.
41. **Liniowe równania różniczkowe w Levi-Civicie i funkcje specjalne.**
    Stałe macierze, wykładnicza mocna i słaba w dokładnych klasach;
    zmienne niekomutujące macierze przez rekurencję współczynników
    i kontrolowany szereg Peana–Bakera; macierz fundamentalna,
    wariacja stałych, niejednoznaczność w klasie wszystkich funkcji
    różniczkowalnych (równanie y'=0), przykład Bessela i Wronskian.
    Uwaga o źródle: Mészáros–Shamseddine (2015), §3.2, tw.6–7
    nie stosować exp(∫A) dla niekomutujących macierzy bez hipotez.
    Ustalić poprawne znaki redukcji Bessela y''=(ν²/t²−1)y−y'/t.
42. **Wielowymiarowa analiza w ciele Leviego-Civity i nieliniowe zagadnienia początkowe.**
    Regularne wielowymiarowe cylindry, pochodne mieszane, Taylor
    i dokładne warunki nośników; lokalny nieliniowy IVP chr.0
    z kontrakcją operatora całkowania w algebrze szeregów, jawny
    warunek samoodwzorowania, zbieżność i właściwa klasa jednoznaczności.
    Słabe przedłużenia klasycznych rozwiązań tylko przy regularności
    i analityczności; odsyłacze ANI1-29–32 zamiast dublowania IFT.
43. **Analityczne równania różniczkowe nad ciałem Hahna.**
    Zmienna funkcji X a parametr t. Formalna rekurencja y'=F(X,y)
    w char.0, klasy silnej/topologicznej zbieżności, ważona algebra
    szeregów (ANI1-35/36), macierz fundamentalna; warunek
    współkońcowości przyrostów wartości, np. exp(aX) formalnie
    sumowalna przy dodatnim wartościowaniu, lecz zbieżność topologiczna
    wymaga odpowiednich cofinal wielokrotności. Char. p i Hasse (ANI1-22/25).
44. **Równania względem parametru formalnego i nośniki rozwiązań w ciele Hahna.**
    Derywacja ciągła vs zachowująca formalne sumy, równania diagonalne
    i rezonansowe, integracja monomów z warunkami istnienia.
    Twierdzenie typu różniczkowego Puiseux Matusinskiego: skończona
    ranga Γ=R^r lex, współczynniki R i derywacja typu Hardy HD0–HD3,
    precyzyjne ograniczenia na nośniki, bez twierdzenia o istnieniu
    każdego rozwiązania. DA-26/27 zachowuje derywacje i Newtonowskość.
45. **Topologia i uzupełnienia ciał Hardiego.**
    Rozróżnienie sieci Cauchy'ego w naturalnym wartościowaniu,
    asymptotycznej granicy po x→∞ oraz zbieżności reprezentantów;
    uzupełnienie R(x)=R(t), t=1/x, jako R((t)),
    d/dx=−t²d/dt, formalna vs rzeczywista zbieżność.
    Wielorangowe grupy wartości (np. R(x,e^x)), współkońcowe progi.
    Ciągłość i przedłużenie derywacji, warunki uzupełnienia
    analitycznego ciała Hardiego; nie zakładać, że dowolne takie
    uzupełnienie jest realizowalne w zadanym ciele Hardiego.
    Aschenbrenner–van den Dries, Cor.6.10: przeliczalna współkońcowość
    i odpowiednie maksymalne ciało Hardiego zawierające H.
46. **Rachunek asymptotyczny i analityczne ciała Hardiego.**
    Asymptotyczne skale Poincarégo, kontrola reszt i różniczkowanie
    ze ścisłymi warunkami, kontrprzykłady bez nich; zależności
    z DA-22, analityczne kiełki, monotoniczne odwracanie i składanie
    tylko przy odpowiednim domknięciu klasy. O-minimalne kiełki
    (GOM), powiązania z transszeregami: tw.6.25 i 8.10 źródła
    *Analytic Hardy fields* oznaczyć zewnętrzne, zweryfikować hipotezy.

## ANI2 (+1, docelowo 43)

43. **Całki zespolone i residua w Levi-Civicie.**
    Rozwinięcie ANI2-37: wzory Cauchy'ego dla pochodnych,
    skończone rodziny biegunów, formuła residuów/argumentu
    w odpowiednich klasach Laurenta i wymiernych. Rozróżnienie
    |w−a|<r od v(w−a)>v(r), granica równych wartościowań,
    warunki regularności przy ewentualnych słabych szeregach.
    Nie powtarzać wykazanego wzoru dla pojedynczej kuli.
    Porównanie konkretnych kul porządkowych i wartościowania
    (pełne topologie naturalne są równoważne) oraz długości
    o wartościach w ciele i rzeczywistych miar w ANI2-38/41. Nie wymuszać
    bezpodstawnej miary Haara dla Hardy/Puiseux/Hahn; całkowanie
    asymptotyczne Hardiego pozostaje DA-22–25.

## ANI3 (+2, docelowo 50)

49. **Operatory hermitowskie i dodatnie w zespolonym ciele Leviego-Civity.**
    Modele c0(LC(C)), konkretna forma sumy x_n ȳ_n, brak skracania
    w dodatnim kwadracie normy przy uporządkowanym ciele reszt,
    wagi, ortogonalizacja i rzuty w odpowiednich klasach;
    macierzowe warunki istnienia sprzężenia, kontrprzykłady
    braku sprzężenia/dopełnienia, dodatnie operatory, B*-algebry,
    aproksymowalność i topologiczna zwartość. Nie deklarować
    ogólnego twierdzenia spektralnego bez dowodu.
50. **Konkretne klasy operatorów nad ciałami Hahna, Puiseux i Hardiego.**
    Po odbiorze 45–48 ponownie sprawdzić zakres. Model X-normowany c0
    o wartościach w uporządkowanych zbiorach/grupach, ranga 2,
    grupy bez przeliczalnej współkońcowości; diagonale, przesunięcia,
    macierze, rezolwenta i formalnie sumowalne operatory.
    Kontrprzykład w k((t^(Z×Z_lex))): dla α=t^(0,1) i przesunięcia S
    równanie (I−αS)y=e_0 wymusza y=(1,α,α²,…), nienależące do c0
    wobec progu (1,0), choć wartościowanie α jest dodatnie.
    Operator/rozwiązanie opuszczające P po uzupełnieniu w LC,
    derywacje na H i H^c (ANI1-45). Bez automatycznego Fredholma
    wyższej rangi.

## ANI4 (+1, docelowo 57)

57. **Wielowymiarowe rozgałęzione szeregi Puiseux i równania quasi-zwykłe.**
    Analityczność funkcji P^n→P a rozgałęziona niezależna zmienna
    wielowymiarowa. Twierdzenie Abhyankara–Junga dla quasi-zwykłego
    monicznego wielomianu nad k[[X_1,…,X_n]], k algebraicznie domknięte
    char.0, wyróżnik X^α·unit. Wspólny mianownik wykładników,
    przykład wyróżnika x+y, lokalizacje i odpowiednie rozdmuchania,
    związek z AG/RGA-14 oraz ANI4-47/54. Wersja analityczna wymaga
    jawnej Henselowskiej klasy i osobnej kontroli zbieżności.
    Char. p: nie przenosić automatycznie, kontrprzykłady TCN-30/31.
    W ANI4-56 uwzględnić Hardy i H^c jako osobny przypadek
    topologii wyższej rangi, nie zawsze f-adycznej.

## Źródła i kontrola

- Mészáros–Shamseddine, ODE i Bessel (2015),
  https://doi.org/10.3103/S1068362315020016 — skorygować wymienione błędy.
- Matusinski (2011), https://www.numdam.org/item/AFST_2011_6_20_2_247_0/
  (tw.1.2/2.14/4.17; dokładne klasy i hipotezy sprawdzić).
- van der Hoeven, *Operators on generalized power series*,
  https://www.texmacs.org/joris/noeth/noeth.html
- Aschenbrenner–van den Dries, *Analytic Hardy fields* (2025),
  https://arxiv.org/abs/2311.07352; Cor.6.10, 6.25, 8.10.
- Aguayo–Nova–Shamseddine, https://doi.org/10.1063/1.4789541,
  https://doi.org/10.1016/j.indag.2014.09.006,
  https://doi.org/10.1134/S2070046617020029.
- Angel Barría Comicheo, *On X-normed spaces and operator theory on c0 over a field with
  a Krull valuation of arbitrary rank* (2018), rozdz.3–4,
  https://mspace.lib.umanitoba.ca/server/api/core/bitstreams/8fd50f3a-69ad-4a57-86cb-17bfe7312367/content
  oraz Shamseddine–Ding, DOI 10.1007/978-3-030-04459-6_26.
- Parusiński–Rond, Abhyankar–Jung, https://arxiv.org/abs/1103.2559.

Pełne dowody, DG-01/E3/S3/R3 z krytycznym odczytem każdego rozdziału,
jawne twierdzenia zewnętrzne z dokładną wersją i hipotezami,
regresje i kontrola techniczna. Nie zastępować dowodu źródłem.
Wszystkie całki z dziedziną, zmienną i miarą. Aktualizować tabele
porównań ANI1-38, ANI2-42, ANI3-48 i ANI4-56 po odbiorach.
Po każdym rozszerzonym tomie pełny odbiór, aktualizacja rejestrów,
manifestów, Reader/CI i pełny PDF.
Dalsza kolejność: TA, następnie AN; nie kryptografia.
