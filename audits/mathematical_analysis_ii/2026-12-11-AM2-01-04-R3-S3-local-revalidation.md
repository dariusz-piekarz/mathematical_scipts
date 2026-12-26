# AM2-01–04 — lokalna rewalidacja DK-01 (11.12.2026)

Właściciel: AM2-DK01-R3S3-2026-12-11. Podstawa: AGENTS.md §5.1, raport diagnostyczny 2026-12-11-AM2-01-04-R3-S3-diagnostic.md oraz historyczny AM2-01-04-uzgodnienie-DG01-E3-2026-12-04.md (blob bd304da76dd09a31473c05312378e4dad1ff00ab), 42 dowody i 17 przykładów. Odczytano aktualne źródła 02–04 i poprawione zakresy odpowiadające 45 zgłoszeniom. W trakcie odczytu wykonano konieczne doprecyzowania S3; następnie odczytano wyłącznie ich różnice i kontekst. Nie powtarzano stabilizacji ani obliczeń niezmienionych przykładów. AM2-01 korzysta z lokalnej rewalidacji udokumentowanej w planie i poprzednim kroku (13/13).

| Rozdział | Blob diagnostyczny | Blob przed odczytem | Aktualny blob | Commit ostatniej zmiany |
|---|---|---|---|---|
| 01 | 49f21b748fe650e4df659601e251e245fd9b34f0 | 425cd4f0c042d9e30d23910b3090986247e579f0 | d59f49a4be995e49ad0414898c1f0ba57d5d4f52 | e40f2b0671520d7db0c4ee4ca4aae6c4744c7a2c |
| 02 | 6dd441091f169d0a96ffa7237ef4f3e580a1b808 | 300abf83c031054401bc08ff240e602d893a6c06 | 06ffa6f3b9788710909a6a32c6e58f0911d59f55 | 3beb3f3460bf04141a17f6a4cddca165fc456c7c |
| 03 | 60fd9ab5505de4acd282339162a7d667c006c661 | 695315a1cc8f441f2f404a224037e8e7150b7795 | 89a54f157f46d4e72229799a66d4b5c027c5745b | adc9c1e9ae6e8acf513373ebbbe2ae8c953fb9b0 |
| 04 | 89ebb85ee2412b17b88a2ced4891120d961584aa | 628df3174407eea672d98d287b2e269359526b05 | 4f1ece7459dbd1748fe2a0c727cae5b220acbcf1 | ca4115608027e4fee92fa38e2c647e7b1dc41de3 |

## Lokalne wyniki (wiersze diagnostyczne)

| AM2 | Zakres | R3 | S3 | Potwierdzenie |
|---|---|---|---|---|
| 02 | 1–30 | PASS | PASS | Konwencje ciągów i sum częściowych, jednoznaczność S,T. |
| 02 | 32–64 | PASS | PASS | N dodatni, granica w E; oba kierunki Cauchy'ego z zupełnością tylko w odwrotnym. |
| 02 | 84–117 | PASS | PASS | Dwa ciągi w E, sumy S,T,A, ogon od m i pusty początek. |
| 02 | 119–131 | PASS | PASS | T:E→F liniowy ciągły; istniejąca suma w E, granica TS w F. |
| 02 | 132–163 | PASS | PASS | Wymiar d=0 osobno, współrzędne skalarne, maksimum tylko przy d≥1. |
| 02 | 164–181 | PASS | PASS | E=ℓ², indeksy wektorów jednostkowych, brak zbieżności w normie. |
| 02 | 207–223 | PASS | PASS | Ciąg teleskopowy i granice u,S w E. |
| 02 | 224–270 | PASS | PASS | S dowolne w E; bloki całkowite, nieujemne maksima, oba kierunki zbieżności. |
| 02 | 271–282 | PASS | PASS | Niezerowe E i v, indeksy dodatnie, dwie różne granice. |
| 02 | 305–352 | PASS | PASS | Normalizacja v, bloki 2j, t_N istnieje i jest jednoznaczne przed rysunkiem. |
| 02 | 353–359 | PASS | PASS | Normowy szereg nieujemnych liczb rzeczywistych. |
| 02 | 360–387 | PASS | PASS | Zupełność, granica w E, indeksy ogona i oszacowanie reszty. |
| 02 | 437–468 | PASS | PASS | Majoranta nieujemna, skończony początek, ogon i oszacowanie. |
| 02 | 469–517 | PASS | PASS | Iloraz od progu niezerowych wyrazów, rozszerzone granice, skalarne kryterium progowe. |
| 02 | 518–532 | PASS | PASS | Dwa ciągi ilorazów i dwa ciągi pierwiastków mają granicę 1. |
| 02 | 533–546 | PASS | PASS | Parametry C,q i N; q=0, oszacowanie reszty przy zupełności. |
| 03 | 36–81 | PASS | PASS | Bijekcja N_+→N_+, A,A' skończone, S istnieje z hipotezy lub zupełności; N≥1. |
| 03 | 131–144 | PASS | PASS | Funkcje części dodatniej i ujemnej, sumy P_N,Q_N,S_N. |
| 03 | 146–168 | PASS | PASS | P,Q,Z i V_0 jawne; wszystkie cykle skończone, wykorzystanie indeksów i kontrola granic. |
| 03 | 169–190 | PASS | PASS | Jawna bijekcja trójkami i rzeczywiste sumy częściowe; zastosowanie grupowania. |
| 03 | 192–200 | PASS | PASS | Fin(N_+) z inkluzją skierowana, typ funkcji sum i granica. |
| 03 | 201–303 | PASS | PASS | Wszystkie pięć warunków, jawny podszereg i liczniki; zupełność tylko w odpowiednich implikacjach. |
| 03 | 318–380 | PASS | PASS | Typ mnożników, skończone F,G, D_F; M=0 oznacza zerowy szereg iloczynów. |
| 03 | 381–426 | PASS | PASS | Znaki, skalarne mnożniki, ogony jednostajne; supremum skończone także przed progiem. |
| 03 | 427–478 | PASS | PASS | Wymiar zero osobno, współrzędne rzeczywiste i zespolone, utożsamienie R z osią rzeczywistą. |
| 03 | 479–500 | PASS | PASS | E=ℓ², e_n jawnie, indeksy i norma; kryterium ogonów i suma. |
| 04 | 1–19 | PASS | PASS | Wspólne ciało, N_0 przed użyciem, operacja na parach ciągów i zgodna reindeksacja. |
| 04 | 70–98 | PASS | PASS | A,B w K, α,β skończone, pokrycie brakujących par dwoma ogonami. |
| 04 | 108–133 | PASS | PASS | Mertens: wspólne K, stałe rzeczywiste i progi całkowite, puste sumy. |
| 04 | 134–141 | PASS | PASS | Rzeczywiste współczynniki i suma S, rekurencja Cauchy'ego. |
| 04 | 142–158 | PASS | PASS | Rzeczywiste dane, c_n i zakres j,n; dolne oszacowanie niezerowych modułów. |
| 04 | 159–178 | PASS | PASS | Ograniczenia P,Q dla wszystkich indeksów, stałe rzeczywiste, dwa skrajne bloki. |
| 04 | 179–193 | PASS | PASS | Wspólne ciało, A,B,C; średnie i liczność wystąpień. |
| 04 | 194–212 | PASS | PASS | Rzeczywiste współczynniki, H_m i progi całkowite, Leibniz i Abel. |
| 04 | 214–229 | PASS | PASS | Bijekcja par z N_+, wszystkie współrzędne w N_0; przejście przez grupowanie. |
| 04 | 230–257 | PASS | PASS | Wspólne ciało wszystkich czynników, r dodatnie, współczynniki d_n; indukcja. |
| 04 | 259–300 | PASS | PASS | Normy E,F,G, norma iloczynowa, kwantyfikatory przy ciągłości w zerze, K stała. |
| 04 | 302–337 | PASS | PASS | Dwuliniowość wystarcza do definicji, ciągłość tylko w twierdzeniach; typy sum. |
| 04 | 338–385 | PASS | PASS | Ciągi, stałe i progi; odwrócone odwzorowanie ma właściwe dziedziny, bez przemienności. |
| 04 | 386–420 | PASS | PASS | Ciągi w E,F, z_n w G, suma T(x,y) bez zupełności G. |
| 04 | 421–458 | PASS | PASS | Średnie po przekątnych: T ciągłe dwuliniowe, typy ciągów, ograniczenia i D. |
| 04 | 459–484 | PASS | PASS | Abel: zbieżność w odpowiednich przestrzeniach, skalarne mnożenie G×K→G. |
| 04 | 485–512 | PASS | PASS | M_d(K), U,V, ξ, E_ij i δ_jk jawne; kolejność mnożenia zachowana. |
| 04 | 513–591 | PASS | PASS | Ciągi i sumy w E,F; P_L,Q_m,H skończone, kontrola ogonów bez zupełności. |
| 04 | 592–607 | PASS | PASS | T:R×R→R, rzeczywiste współczynniki i dowolna bijekcja par; zachowano kontrprzykład. |

## Zależności i technika

Aktualne źródła AM1-08 (3f921b361fc1b9d580b980e2a923e9ecc71e03a3), AM1-09 (4b9c0d0e64d07e895df55dee35619bfa91183783): odczytano kryteria progowe, Cauchy'ego, szeregi nieujemne, geometryczne i porównawcze; zastosowania pozostają zgodne. AM2-01: odczytano aktualne tezy AM1-07,15,21,22,26, GT-07, LA-09/12. Konfiguracja aliasów 34106c0b3626abc4658534b90c8f21454671bfa6 zawiera dokładne przekierowania AM1-20::ma1:thm:exp-log-derivatives→AM1-21, AM1-21::ma1:thm:lagrange→AM1-22, AM1-25::ma1:thm:convex-second-derivative→AM1-26. Nie zmieniano poprawnych historycznych odsyłaczy. Nie uruchomiono produkcyjnego resolvera. Wewnątrz bloku 71/71 unikatowych etykiet, 75/75 lokalnych ref rozwiązywalnych statycznie, 10/10 wystąpień atlasref ma cele w źródłach/aliasach; stos begin/end 4/4; listy etykiet, odsyłaczy i środowisk identyczne względem diagnostycznych blobów, bloki TikZ/listingów/verbatim identyczne 4/4.

Automatyczna bramka terminologiczna 48888045047 na commicie ca411560... FAIL: log zadania 150346981179 nie zawiera REVIEW/ERROR w mathematical_analysis_ii; zawiera zgłoszenia innych skryptów (m.in. AT). Nie wyłączono bramki ani nie przejęto obcego zakresu. Content-only 48888045042 cancelled, RTPC/FSG 48888044991 przy odczycie in_progress. Workflow AM2 mathematical_analysis_ii.yml obejmuje cały tom i kontekst kompilacyjny; brak izolowanego odbioru 01–04. Aktualny CI/PDF/indeks/WebGL pozostaje otwarty. Nie przypisano wcześniejszych CI/PDF nowym blobom. Globalna walidacja zależności i wykonanie walidatorów rejestrów pozostają otwarte.

## Stan

Diagnostyka 40/40; naprawy 58/1377; lokalna rewalidacja 58/1377 (13+16+10+19); aktualny formalny odbiór techniczny 0/40. Zachować DG-01 in_progress, E0 dla 01 i historyczne E3 dla 02–04; nie nadawać nowych formalnych statusów przed techniką. W rejestrach M/E stosować pending_consolidation_revalidation z bieżącym blobem, historyczne reviewed_blob i dowody zachować. Następnie żądanie najmniejszego istniejącego bezpiecznego CI AM2, sprawdzenie rezultatów i PDF, niezależnie od kolejki napraw 05–08.
