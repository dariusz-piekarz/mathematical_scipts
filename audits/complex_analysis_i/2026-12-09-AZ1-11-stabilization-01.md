# AZ1-11 — pierwsza czysta stabilizacja

Źródło: drafts/pl/complex_analysis_i/11-granice-funkcji-holomorficznych.tex, commit wejściowy f9e2265391b16e3af4bfbe2804018eccbfba5dda, blob 85a8aaca49d7abd4f19894a71e52cb9022438b06. Odczyt po obu audytach naprawczych, bez zmian TeX.

| Grupa | R3 | S3 | Uzasadnienie odczytu |
|---|---|---|---|
| 1. Kontekst i typy | PASS | PASS | Metryka C i odziedziczone, skończony promień, O(U), C(U), rząd k=0 i istnienie pochodnych. |
| 2. Zbieżność punktowa i jednostajna | PASS | PASS | Właściwa kolejność epsilon, N, n, z; jawne funkcje U→C. |
| 3. Zbieżność lokalna i na zwartych | PASS | PASS | Koła zawarte w U, ograniczenia i pusty K; nie zakłada się ciągłości w definicji. |
| 4. Równoważność i ciągłość | PASS | PASS | AM1-18 dla otwartego podzbioru C, ciągowa zwartość równoważna zwartości; ciągłość f_n wymagana tylko w drugim wniosku. |
| 5. Półnormy | PASS | PASS | Maksimum skończone z ciągłości; nieujemność, jednorodność, podaddytywność, zero, K pusty; nie wymaga się rozdzielania punktów przez pojedynczą półnormę. |
| 6. Ciąg a rodzina | PASS | PASS | Kolejność i powtórzenia, indeksy dodatnie całkowite; bez utożsamienia z rodziną normalną. |
| 7. Weierstrass: holomorficzność | PASS | PASS | Najpierw ciągłość granicy, następnie lokalny wzór dla f_n; ustalone z i dodatnia dolna granica mianownika; granica całek i holomorficzność jądra dla ciągłej funkcji na śladzie. |
| 8. Weierstrass: pochodne | PASS | PASS | Dopiero po ustaleniu holomorficzności f, różnica holomorficzna; długość 2πR, mianownik >=R-r, współczynnik k!R/(R-r)^(k+1), lokalna jednostajność i przejście na zwarte. |
| 9. Szeregi | PASS | PASS | Sumy częściowe skończone, ich pochodne są sumami pochodnych, granica punktowa zgodna z granicą jednostajną. |
| 10. Majoranty | PASS | PASS | Zależność od K dopuszczona, nieujemne rzeczywiste M_{K,n}, AM1-18/AM2-09, zgodność sum na różnych K przez jednoznaczność punktową. |
| 11. Obszar i izolowanie zer | PASS | PASS | Niepusty spójny otwarty U; funkcja nieidentycznie zerowa; poprawna hipoteza AZ1-09. |
| 12. Hurwitz lokalny | PASS | PASS | Promień rho z domknięciem w U; m>0 z minimum na okręgu; f_n(c)<m/3, na brzegu moduł >2m/3, minimum osiągnięte. |
| 13. Hurwitz dla funkcji bez zer | PASS | PASS | Wybór rho=s/2, izolowane zero f i sprzeczność z globalnym brakiem zer f_n; rozłączność alternatyw dzięki U niepustemu. |
| 14. Składowe | PASS | PASS | Składowe otwarte, zwartość zachowana pod włączeniem V→U, ciąg ograniczeń; puste U. |
| 15. Granica różnowartościowych | PASS | PASS | g_n=f_n-f_n(a) zbieżny na zwartych, niezerowa identycznie granica g, izolowane b, rho=min(s,|a-b|)/2 wyłącza a, sprzeczność z iniektywnością. |
| 16. Kontekst całek | PASS | PASS | Riemann składowo, parametr zespolony i rzeczywista zmienna całkowania; AM1/AM2 nie są użyte jako twierdzenia o holomorficzności. |
| 17. Całka właściwa: teza | PASS | PASS | Wspólna ciągłość, przekroje holomorficzne, a<=b, wszystkie rzędy k i dziedzina H. |
| 18. Ciągłość pochodnych | PASS | PASS | Wspólne koło dla t i t_0, oszacowanie Cauchy'ego z R/2, jednostajna ciągłość na produkcie zwartym, rozkład różnicy na dwie składowe. |
| 19. Sumy Riemanna i różniczkowanie | PASS | PASS | a=b osobno; dla a<b błąd <=epsilon/2, delta niezależna od z na K; Weierstrass oraz granice sum pochodnych. |
| 20. Całka niewłaściwa: teza | PASS | PASS | Jednostajny warunek Cauchy'ego ogonów na każdym niepustym K, wszystkie b,c i z, typy przekrojów i H. |
| 21. Granica całek obciętych | PASS | PASS | Zupełność C dla rzeczywistego B→∞, warunek dla jednoelementowego K, przejście z C→∞ przy ustalonych B,z daje wspólną kontrolę. |
| 22. Pochodne całki niewłaściwej | PASS | PASS | Weierstrass dla ciągu H_{a+n}; potem oszacowanie dla wszystkich rzeczywistych B, skończone pokrycie K kołami z większymi domknięciami w U. |
| 23. Ogony i zależności | PASS | PASS | Brak wymogu całkowalności modułu; rozdzielenie pełnej stabilności krotności i Montela; dowody nie używają późniejszych wyników. |

R3/S3 osobno 23/23, pierwsza stabilizacja 1/2. Nie wykryto nowego defektu. Statyka tekstowa: 10 unikalnych etykiet, 8 dowodów, 13 lokalnych i 20 kwalifikowanych wystąpień odsyłaczy, brak brakujących celów i kolizji z 10 sprawdzonymi zależnościami; zbilansowane środowiska. Zależności: AZ1-01 a896caa7abb4b44ff4c91e52df44242587f041d0; AZ1-02 2a1e7ab32ac47d7ae64154c3df928e2839df4717; AZ1-05 33a89d47427f9b8eb25141b7b898d630dbdea65a; AZ1-08 ef92fab91e4c586a2c6f4d2b47a7015d13536905; AZ1-09 f19902d8567bb532817c8e7b965e4466107565d5; AZ1-10 59178ec593ffaa75288aaa78402276d215a3bef4; AM1-18 d7729f36ef223841b960698843b81bd1262d8693; AM2-09 5c09e6586f1e1605ae13db8211df7a9ab4629a08; AM1-33 34cf004e79f95367e2dede975ae88e464025457a; AM2-32 07af47da4b4b335537959cc34751f5794e7e550d.

Odczyt ręczny, bez wykonawczego P2, pełnego resolvera i pełnych archiwów. Brak CI i formalnych awansów. Następnie druga czysta stabilizacja 23 grup.
