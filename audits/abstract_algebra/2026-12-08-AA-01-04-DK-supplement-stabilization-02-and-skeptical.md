# AA-01–04 — druga stabilizacja i odrębny sceptyczny odbiór czterech dodatkowych jednostek

Właściciel AA-DK01-R3S3-2026-12-08. Przypięty ref cd1390af11b269c33e3dd499b39f51108c856930, plan 07c7c64a50defbb6427f70fb502bb6f59daf588e. Bloby AA-01 21bcc5baacf3af094ee75e096a953b20a2dea58a; AA-02 add7183ff44a6b951818109fc2b00bd92425c367; AA-03 11b4178f0c6a9959a97d7f23799c1a45c0f58a95; AA-04 f299ba1e7a1028e7aabf6c6e98b8aab5a3bdbb1c. Zgodne z pierwszą czystą stabilizacją 2c30b1b16bdafad85bdeb26fa3225f685cd80ec5.

## Faza T2 — ponowny odczyt sformułowania i całego dowodu

| ID | Wiersze | R3 | S3 | Uzasadnienie |
|---|---|---|---|---|
| AA02-DK-P01 | AA-02 211–223 | PASS | PASS | Odsyłacz do aa:wn:rzad-dzieli 164–178 prowadzi do właściwego wyniku; grupa rzędu 2p skończona, p pierwsza. Wniosek tylko ogranicza możliwe rzędy. |
| AA02-DK-P02 | AA-02 733–776 | PASS | PASS | H/N jest podgrupą G/N, przeciwobraz K zawiera N; q surjektywne, oba przyporządkowania odwrotne, kryterium normalności przez sprzężenie prawidłowe. |
| AA04-DK-P01 | AA-04 60–116 | PASS | PASS | Cykliczne przesunięcie zachowuje X, odwracalność T zapewnia potęgi całkowite, relacja T^p=id daje niezależność od reprezentanta. Liczenie punktów stałych nie wymaga wierności działania. |
| AA04-DK-P02 | AA-04 728–769 | PASS | PASS | X jest zbiorem warstw, b bijekcją, T_g permutacją; rho jest homomorfizmem, K działa przechodnio, |K| dzieli gcd(p!,|G|), jądro zawiera się w H. |

T2: 4/4 PASS, brak korekt.

## Odrębna faza sceptyczna — próby zakwestionowania hipotez, typów i przypadków brzegowych

- AA02-DK-P01: p=2 daje dzielniki 1,2,4. Grupa C2×C2 pokazuje, że rząd 4 nie musi występować. Pierwszości p nie wolno po prostu usunąć: p=4 i grupa C8 dopuszczają m.in. rząd 8, lecz dla p=6 grupa C12 ma rząd elementu 3 poza listą 1,2,6,12. Nie ma nieuprawnionej implikacji odwrotnej. PASS.
- AA02-DK-P02: N=G daje jednoelementową odpowiedniość, N={e} daje wszystkie podgrupy. H=N oraz K={N} odpowiadają sobie. Dla G=S3 i N={e} podgrupa generowana przez transpozycję nie musi być normalna — tekst prawidłowo zachowuje ją w bijekcji i osobno rozstrzyga normalność. Bez N⊆H iloraz H/N nie jest określony; bez normalności N w G nie istnieje użyty iloraz grupowy. Warunki są obecne. Utożsamienie klas jest kanoniczne, nie wymaga wyboru reprezentantów. PASS.
- AA04-DK-P01: dla p=2 i G=C2 zbiór X składa się z dwóch krotek stałych; T=id, więc działanie może być niewierne. Dowód nadal daje dwa punkty stałe. Dla grupy nieprzemiennej zachowanie iloczynu e wynika z g_1^{-1}eg_1=e, nie z dowolnej zamiany współrzędnych. Bez pierwszości, np. C2×C2 dla wykładnika 4, nie można wnioskować o elemencie dokładnie tego rzędu. Podzielność p∣|G| nie jest pominięta. Dla j ujemnego T jest bijekcją, a dla reprezentantów różniących się wielokrotnością p zachodzi T^{j+kp}=T^j. PASS.
- AA04-DK-P02: dla p=2 argument nadal działa; H nie musi być normalna a priori. Dla G=S3 i H=<transpozycja> indeks 3 jest pierwszy, lecz nie najmniejszy dzielnik pierwszy |G|, a H nie jest normalna; hipoteza minimalności jest istotna. Bijeckcja b może być dowolna, jej zmiana sprzęga obraz w S_p i nie zmienia jądra. Stabilizator warstwy H jest H bez założenia normalności. Ponieważ p dzieli |K| i p^2 nie dzieli p!, argument nie wymaga dalszych założeń arytmetycznych. PASS.

Sceptyczny odczyt przeprowadzono jako oddzielną analizę po T2; przykłady brzegowe są argumentami kontrolnymi, nie wykonanymi testami programu. Odczytano dodatkowo AA-01 115–127,183–191,590–619; AA-03 26–50,162–187,222–241; AA-02 505–540,645–669. Cztery dodatkowe jednostki: T1/T2/sceptyczny 4/4. Wraz z pierwotnymi jednostkami daje lokalny odbiór teorii 21/21 (2+1), przykładów 10/10 (1+1). Nie jest to formalne zamknięcie całych rozdziałów ani ponowny odbiór historycznych dowodów. Zachowano poprzednie odczyty 27 jednostek; bez nowych zmian TeX.

Formalny DK-01 nadal otwarty: uzgodnienie konwencji pustej półgrupy, mapy pełnego pokrycia i ewentualnych dalszych zależności oraz odbiór techniczny. Nie zmieniano manifestów i formalnych rejestrów, nie uruchamiano CI/PDF. Następny krok: rozstrzygnięcie konwencji półgrupy w ramach kanonicznego słownika i konsolidacja dowodów odbioru AA-01–04, następnie odbiór techniczny bez ponawiania zakończonych odczytów.
