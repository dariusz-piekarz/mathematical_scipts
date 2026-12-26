# AA-05–08 — centralny odczyt sformułowań R3/S3 (08.12.2026)

Ref: 163977b0aed834df7a8853d7c7d0b3b58f84ec9e. Kontynuacja AA-01–04, 22 wcześniejsze zgłoszenia. Odczyt sformułowań, przykładów i tekstu ciągłego poza blokami proof; nie jest to nowy odbiór dowodów. Źródła przypięte:
- AA-05: 05-szeregi-podnormalne-rozwiazalnosc-i-nilpotentnosc.tex, blob 229981111a6344d58bc19cd2a8cea161fef66ee7, 1067 wierszy treści.
- AA-06: 06-iloczyny-proste-polproste-i-rozszerzenia-grup.tex, blob 9986168862d3f576f5f6526eecba215c25a72f91, 754 wiersze treści.
- AA-07: 07-grupy-wolne-prezentacje-i-twierdzenie-nielsena-schreiera.tex, blob 5bbcb4c5e4a479a6cec0582dde10ead4a662566e, 1461 wierszy treści.
- AA-08: 08-grupy-abelowe-torsja-i-iloczyn-tensorowy.tex, blob 83742f470da1914f5e7da1b8a8f7bf03bbb17f0f, 677 wierszy treści.
Wszystkie pod chapters/pl/abstract_algebra. R3/S3 ocenia się oddzielnie. P = brak zidentyfikowanego defektu w tym odczycie, D = defekt, O = otwarte, nie formalny PASS. W szczególności nie traktować odziedziczonego jednoznacznego kontekstu jako automatycznego błędu.

## AA-05

| ID | Wiersze | R3 | S3 | Uzasadnienie i korekta |
|---|---|---|---|---|
| AA05-01 | 45–55, 165–175 | P | D | Ustalić r,s∈Z_{\ge0}, indeksy czynników 0≤i<r, symbol ścisłej normalności i konwencję szeregu długości zero. |
| AA05-02 | 227–232, 253–276 | P | D | C_p w lemacie można odczytać z AA-04, lecz C_n dla dowolnego n nie zostało wcześniej ustalone jako ogólna konwencja. Wprowadzić C_n=(Z/nZ,+) dla n≥1; AA-06 robi to dopiero w przykładzie. |
| AA05-03 | 332–340 | P | D | C_2×C_2 użyto przed definicją iloczynu prostego grup w AA-06. Wskazać działanie współrzędne albo jawnie odesłać do definicji, bez powielania dowodu. |
| AA05-04 | 549–556, 945–955 | P | D | Ustalić w obu definicjach dowolną grupę G oraz całkowity nieujemny indeks i. W górnym szeregu centralnym kontekst G nie może zależeć od poprzedniego, lokalnego lematu; określić q_i:G→G/Z_i(G). |
| AA05-05 | 779–784 | P | D | Punkty a,b,c,d,e powinny należeć do {1,…,n} i być parami różne; użycie e jako punktu koliduje z wcześniejszym oznaczeniem neutralności. Zastąpić literę punktu np. f i wskazać n≥5 całkowite. |
| AA05-06 | 1012–1019 | P | D | Zapis prezentacji <r,s | ...> występuje przed definicją prezentacji w AA-07. W tym miejscu wystarczy opisać grupę symetrii kwadratu przez generatory r,s oraz spełniane równości, bez twierdzenia o prezentacji; zachować istniejące relacje i odsyłacz. |

Dodatkowo: AA05 18–23 jest kanoniczną lokalną definicją prostoty, potwierdza defekt AA04-05 (użycie przed definicją). W 626–627 „pusty szereg” powinien oznaczać szereg długości zero z jednym wyrazem {e}, nie pusty ciąg. W 410–422 rozróżnić równoważność wszystkich czynników (włącznie z trywialnymi) od równoważności po pominięciu czynników trywialnych; do uzgodnienia z dowodem 429–472, który jawnie paruje czynniki.

## AA-06

| ID | Wiersze | R3 | S3 | Uzasadnienie i korekta |
|---|---|---|---|---|
| AA06-01 | 249–258 | P | D | Przed definicją krótkiego ciągu jawnie ustalić N,G,Q jako grupy, skrajne 1 jako grupę trywialną, i:N→G, p:G→Q; strzałki skrajne jako jedyne homomorfizmy. |
| AA06-02 | 305–340 | P | D | Ustalić n∈Z, n≥3, wielokąt w R², grupę izometrii zachowujących wielokąt, zakres i∈{0,…,n−1}, a zapis bez indeksu działania w D_8≅C_4⋊C_2 powiązać jawnie z inwersją. |
| AA06-03 | 360–388 | P | D | Ustalić b∈K, v∈K^×, typ homomorfizmu K^×→Aut(K,+), zbiór wszystkich f_{a,u} jako grupę docelową oraz F_7=Z/7Z z działaniami na klasach przed użyciem. Wykorzystać naprawę AA02-01 i AA02-03. |
| AA06-04 | 453–460 | P | D | W krótkim ciągu kwaternionów nie nazwano p, a następnie użyto p∘s. Podać i:Z→Q_8, i(z)=z oraz p:Q_8→Q_8/Z, p(q)=qZ. |
| AA06-05 | 627–636 | P | D | Dla G={e} nie ma dzielników pierwszych; warunek (3) wymaga jawnej konwencji pustego iloczynu jako grupy trywialnej. Wskazać też, że iloczyn jest skończony. |
| AA06-06 | 721–745 | P | D | Przy zapowiedzi modułu ustalić A jako grupę abelową, a∈A i n∈Z; rozróżnić określenie działania od weryfikacji aksjomatów w AA-08. Wzór na iloczyn tensorowy wyraźnie zapowiedziany i nie wymaga tu nowego dowodu. |

Otwarte uzgodnienie zależności: AA06 489–509 korzysta z F_q i twierdzenia o pierwiastkach wielomianu przed systematycznym wprowadzeniem pierścieni i wielomianów. W dowodzie zidentyfikować grupę automorfizmów z F_q^× przed przeniesieniem podgrupy do zbioru rozwiązań; wskazać wcześniejszą konstrukcję lub dodać lokalne ramy. Nie twierdzimy, że sama klasyfikacja pq jest niepoprawna. Termin „rozszerzenie” w 391–422 używany w intuicyjnym sensie krótkiego ciągu; warto wskazać konwencję, która grupa jest jądrem, a która ilorazem.

## AA-07

| ID | Wiersze | R3 | S3 | Uzasadnienie i korekta |
|---|---|---|---|---|
| AA07-01 | 45–49 | P | D | W abstrakcyjnej parze (F,iota) przed konstrukcją słów zapis ab i ba powinien oznaczać iota(a)iota(b) oraz iota(b)iota(a). Nie utożsamiać elementu S z jego obrazem bez jawnej konwencji. |
| AA07-02 | 70–102, 148–170 | P | D | Ustalić zbiór wszystkich skończonych słów W(A), n∈Z_{\ge0}, operację sklejenia, red:W(A)→W_red(A), przypadek pustego stosu oraz iota:S→W_red(A). Doprecyzować odwracanie litery formalnej dla obu kopii. |
| AA07-03 | 206–213, 346–350 | P | D | Notacja F_r wprowadzona w stwierdzeniu dla r≥2, potem użyta dla r,s≥0; ustalić F_r dla wszystkich nieujemnych całkowitych r i że s_1,…,s_r są parami różne. Przy r=0,1 wykorzystać wcześniej udowodnione przypadki. |
| AA07-04 | 321–327 | P | D | W abelianizacji ustalić Z^{(S)} jako rodziny o skończonym nośniku z dodawaniem współrzędnym, e_s jako rodzinę jednostkową, a naturalny izomorfizm na obrazie iota(s). |
| AA07-05 | 384–405, 407–426 | P | D | W argumentacji zanurzenia j_i jawnie ograniczyć wybór i_0 do I≠∅, x,y∈G_{i_0}; dla pustej rodziny nie ma j_i. Podać zakres n w słowach w czynnikach oraz rozróżnić zbiór słów od zredukowanych. |
| AA07-06 | 959–966 | P | D | W twierdzeniu Banacha–Tarskiego jawnie ustalić N∈Z_{>0}, Q_i∈SO(3), v_i∈R³, f_i:R³→R³, i=1,…,N. Wcześniejszy kontekst 955–957 podaje ogólną postać ruchu, więc nie jest to potwierdzone brakujące założenie o prawdziwości twierdzenia, lecz doprecyzowanie S3. |
| AA07-07 | 985–991, 996–998, 1013–1023 | P | D | W definicji działania powtórzyć jawnie g,h∈G, x∈Y; w definicji paradoksalności E⊆Y oraz typ i zakres indeksów części i elementów g_i,h_j; w lemacie ustalić relację na zbiorze potęgowym Y lub na etykietowanych podzbiorach przy późniejszym rozszerzeniu. |
| AA07-08 | 1133–1163, 1188–1190 | P | D | W lemacie o licznikach ustalić n≥1 całkowite oraz s_j∈{a,ā,b,b̄}, redukcję jako macierz nad F_3; przy definicji stabilizatora wskazać x∈Y i G działającą na Y, albo ograniczyć definicję do sfery i podać jawnie restrykcję działania. |

Otwarte: zapis „wolna baza” i „ranga” warto związać bezpośrednio z własnością uniwersalną pary (F,iota); zweryfikować kanoniczne definicje grafu, drogi, drzewa w innych skryptach i zakres ich odsyłaczy, zwłaszcza AA07 714–789. W 1214–1216 lepiej sformułować aksjomat wyboru dla rodziny indeksowanej (X_i)_{i∈I}, I zbiór, funkcja wyboru f:I→∪X_i; obecna wersja jest zwykłą poprawną wersją dla zbioru niepustych zbiorów, nie zaliczać jako błąd R3. W 1378–1380 wniosek dotyczy kuli domkniętej w R³ z poprzedniego kontekstu, warto dopowiedzieć wymiar. Nie odtwarzać ponownie obliczeń macierzy ani konstrukcji rozkładów.

## AA-08

| ID | Wiersze | R3 | S3 | Uzasadnienie i korekta |
|---|---|---|---|---|
| AA08-01 | 98–107 | P | D | W porównaniu z przestrzenią wektorową jawnie ustalić r∈K, v∈V, V przestrzeń wektorowa nad K. |
| AA08-02 | 191–199 | P | D | W definicji iloczynu rodziny wskazać, że I jest zbiorem, a_i∈A_i, dodawanie współrzędne, zera 0_{A_i}, warunek skończonego nośnika; dla I=∅ otrzymujemy grupę trywialną. |
| AA08-03 | 225–238 | P | D | Ustalić r∈Z_{\ge0}, przypadek pustej sumy i Z^0={0}; w sformułowaniu ilorazowym K jest podgrupą grupy addytywnej Z^r. |
| AA08-04 | 297–307, 321–328 | P | D | W reprezentacji a/b ustalić a,b∈Z, b>0; w definicji części p-pierwotnej jawnie ograniczyć k do nieujemnych liczb całkowitych. |
| AA08-05 | 470–477, 522–539 | P | D | Ustalić n∈Z_{>0} dla podzielności, k∈Z_{\ge0} dla grupy Prüfera i Z[1/2]. Przed argumentem o wolnym module podać kryterium bazy nad Z lub wcześniejszy kanoniczny odsyłacz (brak jawnej definicji wolnego Z-modułu w AA-08). |
| AA08-06 | 563–574 | P | D | Jawnie zdefiniować a⊗v jako obraz (a,v) przez odwzorowanie ⊗, a∈A, v∈B; warunek jednoznaczności pary zapisać jako izomorfizm zgodny z odwzorowaniami dwuliniowymi. |
| AA08-07 | 607–617, 618–659 | P | D | Przed użyciem B/mB zdefiniować mB={mb:b∈B}, podgrupę B jako obraz homomorfizmu mnożenia przez m. Podać regułę naturalnego izomorfizmu [a]_m⊗b↦ab+mB, wskazać m,n∈Z_{>0}. Dowód już wykazuje dobrze określoność i naturalność. |

Dodatkowo: 60–61 wspomina prawy moduł, lecz nie podaje jego pełnej definicji; jako zapowiedź nie jest samodzielną definicją. W 330–341 dla skończonej grupy abelowej można wyraźnie ograniczyć iloczyn do liczb pierwszych dzielących |A| (pozostałe składniki trywialne). W 671–674 ogólny tensor M⊗_R N nad nieprzemiennym R wymaga prawego R-modułu M i lewego R-modułu N; doprecyzować zapowiedź albo ograniczyć ją do pierścieni przemiennych. To istotny kandydat R3 do uzgodnienia z AA-18, nie nowe potwierdzenie twierdzenia.

## Pokrycie i ograniczenia

Odczyt sformułowań poza proof wykonano w następujących zakresach: AA-05 1–1067, AA-06 1–754, AA-07 1–1461, AA-08 1–677, z wyłączeniem bloków proof. W AA-05/06 pierwszy wspólny wydruk był ucięty; ponownie pobrano odpowiednie końcowe i początkowe zakresy, ale granica ucięcia nie była precyzyjnie udokumentowana. Dlatego nie deklarować kompletnego pokrycia AA-05/06 bez odrębnego potwierdzenia nieobciętych zakresów. AA-07 wydruk został uzupełniony zakresem 635–1132; AA-08 odczyt bez obcięcia. Celowane dowody: AA-05 429–472; AA-06 489–509; AA-07 1354–1375; AA-08 575–605, 618–659. Pozostałe dowody nie mają odrębnego pokrycia. Jednostki i zakresy z tabel otrzymują wskazaną ocenę; reszta nie otrzymuje formalnego PASS. Otwarty również pełny odczyt S3/R3 konstrukcji wewnątrz dowodów.

27 nowych zgłoszeń S3 (6+6+8+7); nie doliczano uwag i otwartych uzgodnień. Razem z 22 poprzednimi zgłoszeniami 49, niekoniecznie niezależnych przyczyn. Nie stwierdzono w tej partii nowego jednoznacznie fałszywego twierdzenia z powodu brakującej hipotezy; kandydat R3 w zapowiedzi AA-08 wymaga uzgodnienia. Centralny raport nie modyfikuje TeX, przydziałów ani rejestrów; CI/PDF nie uruchomiono. Następny krok: potwierdzenie pokrycia AA-05/06, następnie AA-09–12.
