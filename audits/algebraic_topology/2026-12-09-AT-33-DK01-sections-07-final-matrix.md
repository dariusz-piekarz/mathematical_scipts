# AT-33 — sekcja 7 i końcowa macierz DK-01

09.12.2026. Przydział właściciela AT, zakres kompletności R3/S3 istniejącego materiału. Źródło a099f556fefd6d305af34e757cbbfd2e236fcf5b → 27593477d80625a595e94944818374494dc1f6aa (4e514bb19c069e59e65c010bfa19d91718301f72) → 0f183baf8a812dddc2afeda9b511aaeb2e9d63e7 (030fe56859b94514d73f867d27251e7704f6c0e1). 12 lokalnych zastąpień i 6 doprecyzowań po odczycie. Odczyt zmienionych sformułowań i ich zastosowań po zapisie; 54/54 etykiet, 16/16 środowisk proof i 5/5 środowisk przykładów identycznych znakowo względem historycznego blobu 176066f05ce2c81fdda17f469a4058f73219eefb. Sekcje 1–6 bez zmian względem odebranej poprzedniej partii. Nie ponawiano rachunków, dowodów, stabilizacji ani 1+1. W nowej części określono typy konstrukcji istniejących w szkicu, nie dodano nowych twierdzeń ani przykładów. Pełna teoria algebroidów Hopfa i konstrukcja MU/BP nadal poza zatwierdzonym zakresem orientacji.

## Macierz
Numery wierszy odnoszą się do końcowego blobu. U64–U77: 4 jednostki formalne i 10 grup tekstu ciągłego.

| Jednostka i zakres | R3 | S3 | Podstawa |
|---|---|---|---|
| U64, 1766–1785, kontekst Maya | PASS | PASS | Algebra C z twierdzenia Milnora, jawne nieujemne całkowite wykładniki i skończony nośnik, rozwinięcia binarne; różne cele obu metod. |
| U65, 1787–1804, def:at-adv-may-weight | PASS | PASS | Waga jednomianu, k-przestrzenie F_m, indeksy m,s,t, warunek sumy stopni, puste słowo, ujemna filtracja zerowa. |
| U66, 1806–1858, lem:at-adv-may-filter | PASS | PASS | Jawne m,l,a,b,s,t, suma podprzestrzeni, tensor nad k; przypadek pustej sumy, zgodność mnożenia, koproduktu i różniczki. Niezmieniony dowód przeniesień binarnych i ograniczenia przez t stosuje się do doprecyzowanej filtracji. |
| U67, 1860–1885, algebra stowarzyszona | PASS | PASS | Jawne ilorazy, suma prosta, obie gradacje i typ z_{i,j}; kwadrat zero, prymitywność, baza z różnych czynników i kompleks stowarzyszony uzgodnione z U66. |
| U68, 1887–1920, thm:at-adv-may | PASS | PASS | Kompleks cobar dla k, trzy indeksy, r>=1, typ różniczki, wzór na generatorach, filtracja kohomologii przez obrazy i jawne ilorazy E_infty, wyczerpanie w t. Zachowano konwencję przed reindeksowaniem, bez ponawiania historycznego rachunku. |
| U69, 1921–1941, źródło i parzystość | PASS | PASS | Konkretny zewnętrzny wynik Ravenela, konwencja wagi i indeksów, parzystość oraz skończoność filtracji z U66; odróżnienie zbieżności algebraicznej od topologicznej. |
| U70, 1943–1951, przykład w tekście | PASS | PASS | Rachunek d_1 h_{1,j} i d_1 h_{2,0}, odwołanie do odebranego cobar; niezmienione dane, bez ponawiania obliczenia. |
| U71, 1955–1970, wieża dla E | PASS | PASS | Jawny typ widma pierścieniowego, s, X, jednostka u_E i strzałka, odwołanie do dokładnej pary; nie zakłada się rozkładu E-modułów jak dla H. |
| U72, 1972–1981, MU i BP | PASS | PASS | Zewnętrzne widma, ustalone p pierwsze, odsyłacz do konstrukcji Thoma, jawna granica zakresu (bez konstrukcji składnika BP). |
| U73, 1983–2003, dane algebroidu | PASS | PASS | A, Gamma, gradacje, dwa typy jednostek, epsilon, Delta, Künneth, bimoduł i sprzężenie; konwencja Ravenela zachowana, u_E konsekwentne. |
| U74, 2005–2043, komoduły i Ext | PASS | PASS | Omawiane dwa algebroidy jako dane zewnętrzne, płaskość, obiekty (M,psi), typ współdziałania, oba aksjomaty, strony działania, morfizmy i komoduł A, stopnie, przesunięcie i prawy funktor pochodny Hom. Nie utożsamia Ext komodułów z modułowym. Pełna aksjomatyka ogólnego algebroidu pozostaje jawnie poza zakresem. |
| U75, 2044–2069, thm:at-adv-novikov | PASS | PASS | Sfera, p, E=MU lub BP, rozróżnione strony, typ różniczki, jawna lokalizacja i grupy docelowe, malejąca zupełna rozdzielająca filtracja oraz ilorazy. Wersja dla sfer, bez rozszerzenia na dowolne widmo. |
| U76, 2070–2083, źródło i rozgraniczenie | PASS | PASS | Tw. 3.1 Ravenela ponownie sprawdzone na s. 416 (PDF indeks 12), konwencja jednostek s. 420 (PDF indeks 16), https://www.sas.rochester.edu/mth/sites/doug-ravenel/mypapers/Novice.pdf. Zachowano odróżnienie lokalizacji i uzupełnienia. |
| U77, 2085–2102, bilans | PASS | PASS | Cele i pierwsze strony czterech ciągów, konwencje, granice przyszłych rozdziałów. Bez deklaracji pokrycia teorii chromatycznej. |

## Zbiorcze rozliczenie
- Sekcje 1–2: U01–U19, 13 jednostek formalnych + 6 grup tekstu ciągłego, raport 2026-12-09-AT-33-DK01-sections-01-02.md.
- Sekcje 3–4: U20–U41, 11 + 11, raport 2026-12-09-AT-33-DK01-sections-03-04.md.
- Sekcje 5–6: U42–U63, 13 + 9, raport 2026-12-09-AT-33-DK01-sections-05-06.md.
- Sekcja 7: U64–U77, 4 + 10.
- R3/S3 77/77 grup (41 formalnych jednostek, 36 grup tekstu ciągłego). DK-01 merytorycznie domknięte. 16/16 dowodów 2+1, 5/5 przykładów 1+1 z wcześniejszych odbiorów; niezmienione bloki i zgodna treść stosowanych wyników. Nie nadawać nowego formalnego DG-01 przed aktualnym CI/PDF według AGENTS §6.

## Zależności i technika
8/8: 7 historycznych zależności zgodnych i AT-07 a186c4026ff3b0f15a9a78bd763bab9709914a7c. Jedyny wpis zależny od AT-33 w obu rejestrach to AT-34, blob c40d47af6909530992eb90251f72a8f6949217b8: przywołuje lem:at-adv-bar wyłącznie dla rozróżnienia rezolucji algebry Hopfa od całkowitoliczbowej grupowej rezolucji bar. Zmiany w AT-33 doprecyzowują typy, indeksy i różniczkę, bez zmiany jej wzoru ani twierdzenia o rzutowości; odsyłacz i rozróżnienie nadal poprawne. Nie zmieniano AT-34 i nie ponawiano jego odbiorów; uzgodnienie zależnego blobu w rejestrach na podstawie tej kontroli.

Dla wcześniejszej partii 9a6c318: resolver 48294238331, struktura 48294238201, indeks 48294238428, polska terminologia 48294238202 PASS. Końcowy blob 0f183baf: 48295460165 AT-DG-AG PASS; resolver 48295460285, indeks 48295460616, polska terminologia 48295460741 jeszcze nieukończone w chwili odczytu. Bramka 48295460181: trzy nierozliczone trafienia, jedno AT-33:984 (włączenia składników sumy klinowej), dwa LA. W AT nie chodzi o embedding; dokładny fingerprint 90598b2c21a179ff4a7e93cb9b8c9b9875ceacaaf470c1755efdd4bf9b14a2aa rozliczono indywidualnie w catalog/math_standards_reviews.json (40d815f8f80d871a791ddfd1122bfd835c4523de). Nie rozliczano cudzych LA. Odbiór PDF, końcowe CI, formalne DG-01 oraz pełny globalny skan archiwów i P2 otwarte. Historyczny PDF dotyczy starego źródła, nie jest dowodem nowej kompilacji.
