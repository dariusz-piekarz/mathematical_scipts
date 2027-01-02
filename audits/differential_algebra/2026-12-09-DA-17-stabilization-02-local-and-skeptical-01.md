# DA-17 — odbiór lokalny i sceptyczny odczyt sekcji 1–3 (09.12.2026)

DA-owner. Źródło niezmienione: 517328331bed209601a9506c7107ea13d759c1b5, 1483 wiersze, 24 etykiety, 13 bloków proof. Odczytano AGENTS, aktualne standardy, plan, rejestry i ostatni raport. Zależności 7/7 zgodne. 

## Lokalny odczyt pięciu grup po zmianach drugiej rundy
Numeracja repair-audit-02.
| Grupa | R3 | S3 | Wynik |
|---|---|---|---|
| 2. Kolchin i realizacja | PASS | PASS | C_{LB}=B, ograniczenie do L, przedłużenie ustala Ω i zgadza się na L,B, a więc na LB. Złożenie przedłużeń i iniekcja przez ograniczenie do LB. Tw.3.21 i Notation 3.1/3.22 potwierdzają tę samą parametryzację dla LB oraz B-punktów. |
| 15. GL_n | PASS | PASS | M_n(F), I_n, DY jawnie określone; obliczenie niezmienione: (Y+εDY)Y^{-1}=I+ε(DY)Y^{-1}. |
| 17. Rozszerzenie logarytmiczne | PASS | PASS | Spec U→Spec N jest surjekcją, więc obraz punktu leży w tym samym otwartym podschemacie; faktoryzacja ewaluacji i inkluzja K(q)⊆N. Dla σ(g) ta sama argumentacja, σ(K(g))=K(σ(g)); obie inkluzje kompozytów przez zamknięcie na D. |
| 19. Geometria Weierstrassa | PASS | PASS | W punktach domkniętych x−a, y lub s są parametrami lokalnymi; ω=dx/y=2dy/P'(x) lub −2ds+s dw/w. Otwartość zbioru regularności i nieznikania racjonalnej sekcji odwracalnego snopa; niepuste dopełnienie domknięte zawierałoby punkt domknięty. Równość po zmianie bazy zstępuje przez iniekcję tensorowania nad F; zachowana niezmienniczość translacyjna. |
| 20. Rozszerzenie Weierstrassa | PASS | PASS | Wyróżnik jawny w tezie, b≠0 i Du≠0, v=Du/b, ω_O(dlog(p))=b określa element T_OE⊗K; K⟨p⟩=K⟨u⟩, stałe C, zastosowanie kryterium. Du=0 daje u∈C; brak wniosku, że grupa zawsze jest całą E. |

Rozliczenie zgodnie z AGENTS §5.1: dla nowego materiału istotne poprawki wymagają dwóch czystych odczytów po ostatniej zmianie. Wyjątek jednorazowej rewalidacji dotyczy jednostek mających już formalny DG-01/E3, a DA-17 takiego nie ma. W grupie 15 korekta jest doprecyzowaniem oznaczeń bez zmiany rachunku i jego znaczenia (porównanie part-02), więc po lokalnym odczycie uznajemy dwa odczyty. Dla grup 2,17,19,20 traktujemy dodane argumenty i jawne typy zachowawczo jako istotne: bieżący odczyt jest pierwszym czystym na aktualnym blobie, potrzebny drugi odrębny odczyt. Nie powtarzamy odbiorów pozostałych grup. Historyczne 37/37 pierwszej rundy zachowane; aktualnie każda grupa ma ≥1 czysty odczyt, 33/37 ma ≥2. Wcześniejszy plan „domknąć 2/2 po lokalnym odczycie” skorygowano w tym zakresie.

## Sceptyczny odczyt sekcji 1–3 (17 grup z repair-audit-01)
Na niezmienionym zakresie dwóch czystych odczytów.
| Grupa | R3 | S3 | Próba podważenia i wynik |
|---|---|---|---|
| 1 | PASS | PASS | D=0 na K jest dozwolone; C=K; nie założono z góry algebraicznej domkniętości. Wspólna D oznacza przedłużenie, a nie dowolną derywację. |
| 2 | PASS | PASS | S=∅, r=0, pochodne rzędu 0; ciało ułamków generowanych pochodnych jest zamknięte na D. Nie utożsamia się skończonego generowania różniczkowego ze skończonym stopniem. |
| 3 | PASS | PASS | M nie musi równać się F; odwrotność tylko dla bijekcji, komutowanie D i ustalanie K. |
| 4 | PASS | PASS | Nie wystarcza samo różniczkowe domknięcie: jawne nasycenie i silna jednorodność, moc dziedziny F<κ, realizacja typu nad K i jądra ewaluacji. DCF nie zakłada skończonego trdeg K. Wyniki modeloteoretyczne jawnie zewnętrzne, por. Brouette–Point s.4–5. |
| 5 | PASS | PASS | p może mieć wielokrotne zera, ale minimalny q rozdzielczy w char.0; przedłużenie D do algebraicznego M, układ p(X)=DX=0; nie zakłada się algebraicznej domkniętości C. |
| 6 | PASS | PASS | F_1,F_2 nie muszą zawierać K; podpierścień jest dziedziną jako podpierścień U, brak problemu z zerowymi sumami; kompozyt zachowuje D tylko dla podciał różniczkowych. |
| 7 | PASS | PASS | C_F=F∩Ω, nie C_K; minimalna relacja wyklucza zanik współczynnika, s=1 prowadzi do sprzeczności z niezależnością. Tensorowanie po C_F, a nie po K. Mnożenie rozszerza się przez dwuliniowość i własność uniwersalną. |
| 8 | PASS | PASS | B może nie być algebraicznie domknięte; dowód używa wyłącznie B⊆Ω, C_F⊆B oraz q≠0. Dla B=C_F daje C_F; dla B=Ω daje Ω. |
| 9 | PASS | PASS | Ustalenie C_L punktowo, a nie tylko σ(C_L)⊆Ω; każdy σ nad K i obie strony kompozytu. Definicja zgodna z przytoczeniem Kolchina w Brouette–Point s.5. |
| 10 | PASS | PASS | Brak nowych stałych nie jest wbudowany w definicję. Prop.9 jest wynikiem zewnętrznym obejmującym niealgebraicznie domknięte C_K; odczyt s.5 źródła wtórnego. |
| 11 | PASS | PASS | Dla automorfizmu U nad K może nie ustalać Ω punktowo, lecz zachowuje Ω jako zbiór; τ^{-1} zapewnia odwrotną inkluzję. Przejście od wszystkich automorfizmów do zanurzeń dzięki jednorodności. |
| 12 | PASS | PASS | Nie utożsamiono C z Ω, ani K z jego algebraicznym domknięciem; L/K ustalone w sekcjach 3–4. |
| 13 | PASS | PASS | Gal_Ω i gal różne dziedziny działania; pierwszy ustala KΩ, a zatem Ω. |
| 14 | PASS | PASS | Dla K i L stosuje się wniosek o dołączeniu Ω przy C_L=C; nie zakłada się Ω=C. |
| 15 | PASS | PASS | σ(L) nie musi równać się L, ale σ(L)Ω=LΩ; obraz L' ma C_{L'}=C; izomorfizm tensorów i pierścieni, niezależność reprezentacji ułamka, zachowanie D i jedynki, jednoznaczność z generowania. |
| 16 | PASS | PASS | Składanie zwykłych zanurzeń może być niewykonalne; transport przez bijekcję z automorfizmami rozwiązuje problem, daje neutralny i odwrotny. |
| 17 | PASS | PASS | j jest homomorfizmem, a obraz stabilizatorem L jako podciała, nie stabilizatorem punktowym. Odwrotna inkluzja wymaga γ(L)=L, nie tylko γ(L)⊆L. |

Sceptyczny odbiór 17/37; bez napraw w sekcjach 1–3. Odrębna kontrola sekcji 4–6 pozostaje otwarta. 
## Techniczna i źródłowa kontrola pomocnicza
Sprawdzono programowo wszystkie 45 wystąpień ref/eqref/atlasref (36 różnych celów) względem aktualnego DA-17 oraz 7 plików zależności: brak nieistniejących celów, zagnieżdżenie środowisk PASS, 24 etykiety, 13 dowodów, brak form „karta/karcie” w źródle. Nie jest to uruchomienie produkcyjnego resolvera ani skanera terminologii.
Zależności: DA-01 c0d502ae1e1295121ed1b18bbe9ee745d37f6886; DA-02 7b5a9bef7ad0ae3dda5a2fecd7638ca2c7b6b539; DA-05 727df7ec9ed0345022bdb511849dd683b7688179; AA-18 e7569717f17b0b5c40307406b5f783a444989aa4; ALG-19 cf28b282a59d8fd69a521ee7f6c4c79951541b5b; ALG-20 fc65b9d0f923fb72920b8bca571918910ebe99da; ALG-04 ae439f8c70f08db07b339bf94118b71202a7ca52.
Odczytano obrazy stron 4,5,13,14 Brouette–Point (https://arxiv.org/pdf/1512.05998), 7–8 Kumbhakar–Srinivasan (https://arxiv.org/pdf/2507.16435) i 15 Blázquez-Sanz–Morales-Ruiz (https://arxiv.org/pdf/0901.4480). Zgodność algebraicznych realizacji w pełnym zakresie pozostaje szczególnym celem sceptycznego odczytu sekcji 4–6. Pełny odczyt monografii Kolchina i wskazanej strony Silvermana nadal otwarty.
Następnie drugi czysty odczyt grup 2,17,19,20 sekcji 4–6, a potem sceptyczny odbiór sekcji 4–6. Formalne R3/S3/DK-01, E3/DG-01, przykłady, pełny grep archiwów, resolver i CI/PDF otwarte. Bez aktywacji i zmian źródła. DA-16 odbiór techniczny odrębny.
