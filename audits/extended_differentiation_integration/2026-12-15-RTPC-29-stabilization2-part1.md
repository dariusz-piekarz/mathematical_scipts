# RTPC-29 — domknięcie pierwszej stabilizacji i druga stabilizacja, partia 1 (15.12.2026)

Podstawa ITER6 41f82827590b11753a48ec777fd2fa5991dbd140, niezmieniony blob rozdziału 24ac4c70026d351b9fbe660995fd8c0d598567cc. Zakres: pierwszy czysty odczyt ostatniego wniosku, następnie odrębny drugi odczyt pięciu jednostek sekcji 1–2. Nie otwierano pozostałych dwunastu jednostek w ramach pierwszej rundy.

## Domknięcie pierwszej rundy

| Jednostka | R3 | S3 | Wynik |
|---|---|---|---|
| rtpc:cor:vector-stieltjes-density i dowód | PASS | PASS | Czysty odczyt po naprawie. Borelowski przedstawiciel w istnieje na mocy RTPC-28; n jest miarą na uzupełnieniu mu, ograniczenie do borelowskich zbiorów daje m_G. Każdy skończony podział borelowskiego A w uzupełnieniu można rozłączyć i dopełnić w A bez zmiany wartości n; stąd równość wariacji. Na D={norma w>0} równoważność zbiorów zerowych wynika z wyczerpania przez {norma w>=1/k}; na dopełnieniu D miara nu jest zerowa. Wersja f zerowa poza D jest silnie mierzalna względem uzupełnienia mu. Zmiany przedstawicieli nie wpływają na klasę B(f,w). Kierunek inkluzji uzupełnień poprawny: nu<<mu oznacza, że każdy mu-zerowy zbiór borelowski jest nu-zerowy. Tożsamość ważona na uzupełnieniu mu przez borelowskiego przedstawiciela, potem na nieujemnych funkcjach przez zbieżność monotoniczną. Ograniczony operator B(v_j,·) komutuje z całką Bochnera; proste przybliżenia zerowe poza D, norma różnicy obu operatorów ograniczona przez normę B razy błąd L1(nu). Przypadek D pustego, a=b lub B=0 daje zero. Brak nowych usterek. |

Pierwsza czysta stabilizacja zakończona: 13/13 jednostek, 9/9 dowodów, wszystkie cztery sekcje. Świadectwa wcześniejszych partii 1–4 zachowane; naprawy lokalne nie zmieniły pozostałych odebranych zakresów.

## Druga stabilizacja sekcji 1–2

| Jednostka | R3 | S3 | Wynik |
|---|---|---|---|
| Kontekst i dwie generalizacje | PASS | PASS | Czysta: a<=b, Banach nad R lub C, ciągły dual nad tym samym ciałem. Rzeczywiste przyrosty integratora skalarnego działają również na zespolonym X; integrator wektorowy wymaga skalarów z K. Dwa wektory nie mają domyślnego iloczynu, parowanie musi być zadane. |
| rtpc:def:vector-rs-ks | PASS | PASS | Czysta: skończony podział, znaczniki w domkniętych komórkach, średnica i kryterium jednostajne; w KS cechowanie dowolne dodatnie, minimum dwóch cechowań i lemat Cousina gwarantują istnienie wspólnego podziału, norma różnicy dwóch kandydatów <2 epsilon. Dla przedziału jednopunktowego odrębna konwencja. |
| rtpc:thm:vector-rs-bv i dowód | PASS | PASS | Czysta: suma na rozdrobnieniu minus pierwotna teleskopuje względem przyrostów każdej starej komórki; odległość nowych i starych znaczników ograniczona średnicą starego podziału, suma norm przyrostów <=V. Wspólne rozdrobnienie dwóch podziałów daje sumę dwóch modułów ciągłości; wybrany ciąg podziałów o średnicy dążącej do zera jest Cauchy w X, dowolny podział porównany z nim daje jednostajną granicę. Norma sumy <=V sup normy f; cechowanie eta/2 przy otwartych otoczeniach daje średnicę <eta. V=0 i a=b poprawne; brak potrzeby prawostronnej ciągłości integratora. |
| rtpc:thm:bochner-ks i dowód | PASS | PASS | Czysta: g rzeczywista, BV, prawostronnie ciągła, dystrybuanty RTPC-10 i RTPC-11 tożsame także w a i b. Silna mierzalność i całkowalność normy względem uzupełnionej wariacji; dodatnia miara: przybliżenie proste w L1, skończone skalarne cechowania z błędem epsilon/(1+suma norm), majoranta sumy różnicy <2 epsilon, błąd całki <epsilon. Dowolność epsilon/4 daje kryterium KS. Dla znaku zmiennego części Jordana są skończone, zerowe w a, dystrybuanty prawostronnie ciągłe, ich różnica to g-g(a); oba uzupełnienia zawierają uzupełnienie wariacji, normy całkowalne. Minimum cechowań i liniowość w przyrostach dają tezę. Zero miary i przedział jednopunktowy rozliczone. |
| Akapit o słabych całkach | PASS | PASS | Czysta: uzupełniona skończona dodatnia miara, wskazane cztery właściwe definicje, Gelfand z wartościami w dualu, Pettis wymaga swojej całkowalności przed wzorem dla x'. Nie wyciąga się normowej zbieżności KS z samych skalaryzacji ani nie deklaruje nieudowodnionej równości klas całkowalności. |

Zależności zweryfikowane przez zgodność blobów na przypiętej podstawie: RTPC-04 9341c0b1629f30630e736782dd10edd5a5bb6bdc; RTPC-10 6a2152541a224046b85a11986d38876408edacd7; RTPC-11 033bdc2e4f1d4d6936d24a9a4348c540cba36b8d; RTPC-22 0fd7a8e40ecd2149f495e405b1580a33b9b29aff; RTPC-23 39db9c77e4311609e37f6a24a9940400621965af; RTPC-24 46d373f8d6d110f224173456cf8a666173ca177d; RTPC-25 88cbd3ebd86ad248036ba46e53c5c93a6ec53868; RTPC-26 e1ffa1d80de8b2ad35a55ed10821a7b672377bc7; RTPC-27 9e3e3c4ddb940d4f6d9f3fd16984dd8030a05e77; RTPC-28 3d30a3f4e98962fb85c78245c078327b4952cc22. Zastosowano wcześniejsze odczyty definicji i twierdzeń, bez ponownego audytu właścicieli.

Kontrola statyczna źródła: 11/11 różnych etykiet, 9 środowisk proof, prawidłowe zagnieżdżenie środowisk, zero środowisk przykładowych. Brak samodzielnych przykładów lub rachunków o ich funkcji według kumulatywnego odczytu pierwszej rundy; nie wykonano dodatkowej rundy przykładów. Bez zmian źródła, bez CI/PDF i bez formalnego awansu rejestrów. Druga stabilizacja: 5/13 jednostek, 2/9 dowodów.

**RTPC-29 — Następnie:** druga stabilizacja całej sekcji 3 (cztery jednostki i cztery dowody), bez ponawiania sekcji 1–2 drugiej rundy ani pierwszej rundy.
