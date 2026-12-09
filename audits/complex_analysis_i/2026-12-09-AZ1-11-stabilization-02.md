# AZ1-11 — druga czysta stabilizacja

Commit wejściowy 8c893e849c62105626ab887991d0e8740e3ff62c; źródło drafts/pl/complex_analysis_i/11-granice-funkcji-holomorficznych.tex, blob 85a8aaca49d7abd4f19894a71e52cb9022438b06, identyczny z pierwszym czystym odczytem. Drugi odczyt ręczny całego rozdziału, z naciskiem na zgodność hipotez zależności i przejścia graniczne. Nie zmieniano TeX.

| Grupa | R3 | S3 | Drugi odczyt |
|---|---|---|---|
| 1. Kontekst i typy | PASS | PASS | Metryka odziedziczona, skończony promień, domknięcia w C, przestrzeń liniowa C(U), O(U) zgodne z AZ1-02; pochodne wszystkich rzędów z AZ1-08. |
| 2. Zbieżność punktowa i jednostajna | PASS | PASS | AM1-18 dopuszcza dowolny zbiór X i K=C jako ciało skalarów; N dla zbieżności jednostajnej nie zależy od z. |
| 3. Zbieżność lokalna i na zwartych | PASS | PASS | Lokalne koło może być wybrane niezależnie od epsilon; definicja AM1-18 przez otoczenie jest równoważna dzięki bazie kół. |
| 4. Równoważność i ciągłość | PASS | PASS | U otwarty w C spełnia dokładną hipotezę odwrotnej implikacji w AM1-18; ciągowa zwartość jest równoważna zwartości; nie potrzeba spójności. |
| 5. Półnormy | PASS | PASS | Maksimum na K niepustym; osobna wartość na K pustym; aksjomaty półnormy z modułu, prawidłowy typ C(U)→[0,+∞). |
| 6. Ciąg a rodzina | PASS | PASS | Indeksowanie przez dodatnie liczby całkowite nie utożsamia ciągu ze zbiorem wartości. Brak przedwczesnego odwołania do Montela. |
| 7. Weierstrass: holomorficzność | PASS | PASS | Domknięte koło w U; ustalenie z pozwala zastosować AZ1-05 do ciągłych funkcji na śladzie, z błędem ograniczonym przez p_okregu(f_n-f)/(R-|z-c|). Twierdzenie o jądrze AZ1-08 wymaga tylko ciągłości licznika, więc brak kołowości. |
| 8. Weierstrass: pochodne | PASS | PASS | AZ1-08 dla różnicy f_n-f po wykazaniu holomorficzności; długość 2πR i potęga k+1 dają dokładnie k!R/(R-r)^(k+1); r=R/2 daje lokalną jednostajność dla każdego k. |
| 9. Szeregi | PASS | PASS | AZ1-02 zapewnia domknięcie na sumy skończone; liniowość pochodnej iterowana k razy, w tym k=0. Granica jest granicą sum częściowych szeregu pochodnych. |
| 10. Majoranty | PASS | PASS | AM1-18 stosowane osobno do u_n|_K, AM2-09 do sumy supremów; dla K={z} zbieżność punktowa, zgodność ograniczeń z S przez jednoznaczność; K pusty uwzględniony. |
| 11. Obszar i izolowanie zer | PASS | PASS | AZ1-01 definiuje obszar jako niepusty spójny otwarty; AZ1-09 wymaga f nieidentycznie zerowej, dokładnie tak w tekście. |
| 12. Hurwitz lokalny | PASS | PASS | D(c,r) jest ograniczonym obszarem, f_n ciągła na domknięciu i holomorficzna w środku; hipoteza braku zer tylko wewnątrz wystarcza do AZ1-10. Minimum brzegu istnieje i jest >2m/3, a wartość w c <m/3. |
| 13. Hurwitz dla funkcji bez zer | PASS | PASS | Wybór s/2 zapewnia domknięcie w kole izolacji; N zależy od r, co wystarcza dla sprzeczności z brakiem zer wszystkich f_n. Rozłączność alternatyw na niepustym U. |
| 14. Składowe | PASS | PASS | Składowa otwartego podzbioru C jest otwarta, zawieranie V→U ciągłe zachowuje zwartość; dla U pustego brak składowych. |
| 15. Granica różnowartościowych | PASS | PASS | p_K(g_n-g) kontrolowana przez błąd na K i w a; stałe odejmowanie zachowuje holomorficzność. Promień połowy minimum wyłącza a także z domknięcia; g_n nie może mieć zera w tym kole. |
| 16. Kontekst całek | PASS | PASS | Całka składowa Riemanna i zmienne z,t rozróżnione; AM1-33 i AM2-32 odsyłacze tematyczne, nie przesłanki holomorficzności. |
| 17. Całka właściwa: teza | PASS | PASS | F wspólnie ciągła na produkcie, przekroje holomorficzne, H dobrze określona dla każdego z; definicja pochodnej z przekroju, k=0. |
| 18. Ciągłość pochodnych | PASS | PASS | Wspólne koło dla wszystkich t; kompaktowy produkt zapewnia jednostajną kontrolę w t; pochodna w z przy t_0 holomorficzna. Nierówność trójkąta daje ciągłość łączną także na końcach [a,b]. |
| 19. Sumy Riemanna i różniczkowanie | PASS | PASS | a=b bez dzielenia przez b-a; dla a<b krok siatki niezależny od z, suma błędów <=epsilon/2. Granica jednostajna na K i granica pochodnych z Weierstrassa; druga granica sum Riemanna jest tą samą granicą punktową. |
| 20. Całka niewłaściwa: teza | PASS | PASS | Parametr obcięcia rzeczywisty, warunek wszystkich b,c>=T; nie żąda całkowalności bezwzględnej ani ograniczenia pochodnych pod całką. |
| 21. Granica całek obciętych | PASS | PASS | Dla pojedynczego z kryterium Cauchy'ego i zupełność C; przy ustalonych B,z przejście C→∞ nie zmienia wspólnego progu T, więc oszacowanie obowiązuje dla wszystkich z∈K. |
| 22. Pochodne całki niewłaściwej | PASS | PASS | Ciąg H_{a+n} służy wyłącznie holomorficzności H; oszacowanie Cauchy'ego dla dowolnego rzeczywistego B oraz skończone pokrycie K daje pełną granicę B→∞, nie tylko podciąg. |
| 23. Ogony i zależności | PASS | PASS | AM1-33 jako źródło kryterium Cauchy'ego; jego wersja zespolona uzasadniona bezpośrednio zupełnością C. Łańcuch AZ1-08→Weierstrass→Hurwitz i całki; AZ1-09/10 dostarczają izolacji i minimum, bez odwołań do AZ1-11 w przywołanych dowodach. |

Druga czysta stabilizacja 23/23, R3 i S3 osobno 23/23. Teoria 2/2 na niezmienionym blobie. Statyka tekstowa: 10 różnych etykiet, 8 dowodów, 13 lokalnych i 20 kwalifikowanych wystąpień odsyłaczy; wszystkie cele istnieją, brak kolizji z dziesięcioma bezpośrednimi zależnościami, środowiska zbilansowane. Zależności zachowały bloby z pierwszej stabilizacji: AZ1-01 a896caa7abb4b44ff4c91e52df44242587f041d0; AZ1-02 2a1e7ab32ac47d7ae64154c3df928e2839df4717; AZ1-05 33a89d47427f9b8eb25141b7b898d630dbdea65a; AZ1-08 ef92fab91e4c586a2c6f4d2b47a7015d13536905; AZ1-09 f19902d8567bb532817c8e7b965e4466107565d5; AZ1-10 59178ec593ffaa75288aaa78402276d215a3bef4; AM1-18 d7729f36ef223841b960698843b81bd1262d8693; AM2-09 5c09e6586f1e1605ae13db8211df7a9ab4629a08; AM1-33 34cf004e79f95367e2dede975ae88e464025457a; AM2-32 07af47da4b4b335537959cc34751f5794e7e550d.

Nie wykonano P2, pełnego resolvera, pełnego skanu archiwów ani kompilacji szkicu. Bez formalnego awansu, CI i zmian ITER6. Następnie sceptyczny odbiór 23 grup, później przygotowanie integracji.
