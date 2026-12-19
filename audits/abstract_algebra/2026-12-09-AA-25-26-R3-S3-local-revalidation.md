# AA-25–26 — naprawy R3/S3 i jednorazowa rewalidacja (09.12.2026)

Właściciel AA-DK01-R3S3-2026-12-08. Zakres: ostatnie 12 pierwotnych zgłoszeń, 5+7, wszystkie S3, z 2026-12-08-AA-25-26-R3-S3-central-review.md (blob 361d90b9d85d2318bcb3885ac2b8db99b247af3b). Ref wejściowy afe314948adc6e045d869393ddae8611a8ed3b62. Zgodnie z AGENTS.md §5.1 odczytano raz zmienione sformułowania, dowody i bezpośrednio dotknięte zastosowania, bez ponawiania historycznych audytów.

Oba bloby wejściowe zgodne z diagnozą. E3/DG-01 historycznie udokumentowane, obecne formalne wpisy E0/migration_technical_pending i in_progress (reviewed_blob AA-25 24a57daf52e8eaaf41455a461b831ef366dc28f6, AA-26 6698847cf3715350598580118c1a00599b211a9f). Rejestry odnotowują zachowanie wcześniejszych odbiorów merytorycznych po migracji; nie nadajemy formalnego awansu. Dowody historyczne: 2026-12-05-AA-22-25-skeptical-confirmation.md, 2026-12-06-AA-26-E-DG01-repair.md, 2026-12-06-AA-global-consistency-revalidation-final.md oraz audyt renumeracji AL z 07.12.

| Rozdział | Blob wejściowy | Blob końcowy |
|---|---|---|
| AA-25 | ebe32d859d5edbd97fec65bb2d9ab9623740fba6 | 7e79d68c7760a2326e9304d78adfacbb988de594 |
| AA-26 | 8832d1b950abf907cb065ae0a49c4c3c8d901d7f | 29434f168b60212bce0ec56c4c25914a075053c3 |

Commity źródłowe: f611e54b94e3349ee3ef5e2c955e141b5d115f4a, 9ea21472b2c0bd95e5514ccc381154736635a170. Korekty z jednorazowego review: 603ba814d8c069313d951e9b400146a8b8d2010b, 2e3ff039f3bd87be9b556a693325723d44fe54a1; odczytano wyłącznie ich różnice. Ref końcowy źródeł 2e3ff039f3bd87be9b556a693325723d44fe54a1.

| ID | R3 | S3 | Wynik lokalnego review |
|---|---|---|---|
| AA25-01 | PASS | PASS | [v], [A], działanie, współrzędne i punkty w nieskończoności; rho jest homomorfizmem o jądrze ±I_2 i surjektywnym przez skalowanie wyznacznika. |
| AA25-02 | PASS | PASS | Stabilizatory, orbity i zbiór zliczanych par jawnie określone; 2(N-1) i suma wkładów orbit liczą ten sam zbiór; tabela ma całkowite n. |
| AA25-03 | PASS | PASS | Całkowite k,n, konwencje C_n,D_{2n}, jednostka urojona, zakres j i działanie na prostej rzutowej; n=1 i n=2 poprawne. |
| AA25-04 | PASS | PASS | SO(3), SU(2), V i iota z normą przez ujemny wyznacznik; Ad zachowuje ślad i hermitowskość, pi ma jądro ±I_2 i jest surjektywne według zachowanej konstrukcji; theta dobrze określone przez wspólne jądro. H o normie 1, t rzeczywiste. |
| AA25-05 | PASS | PASS | Zbiory X_T,X_O,X i pełne stabilizatory w SO(3), homomorfizmy permutacyjne. Dla T wierny obraz zawiera 12 elementów; transpozycja ustalałaby dwa niezależne wektory, więc byłaby identycznością; rząd 24 wykluczony. Dla O wierne działanie na przekątnych daje górne ograniczenie 24, podgrupa macierzy ze znakami ma 24 elementy. W X niezależne znaki, iloczyn skalarny i Q_1,Q_2 w stabilizatorze; wniosek stosuje rho(H). |
| AA26-01 | PASS | PASS | Odsyłacz do definicji, norma euklidesowa, typy A,P,S, dodatni rzeczywisty pierwiastek det P; skala daje det S=1. Ta sama iota, pi i rho oraz theta z AA-25. |
| AA26-02 | PASS | PASS | Parametr n całkowity, A,J unitarne o det 1, prezentacja a,j→A,J; ±I_2 zamiast skalarów; model przeciwobrazu diagonalnego z λ^{2n}=1, także n=1. |
| AA26-03 | PASS | PASS | Pełne stabilizatory z AA-25, ciągi dokładne przez -I i ograniczenie pi z ustalonym izomorfizmem; m dodatnie całkowite, pi(u)=g; jądro ma rząd 2, parzystość m określa rzędy podniesień. |
| AA26-04 | PASS | PASS | Reprezentacje zespolone, charaktery, automorfizm alpha, całkowity parametr kąta, ustalony c i zakres ℓ. Równanie Zr_1(k)=r_2(k)Z dla wszystkich k, typy macierzy i I_3; niezerowość det(X+tY) przez wartość w i oraz polaryzacja są poprawne. Twierdzenie o bazie charakterów znaleziono w TR-02; kompilacyjny resolver pozostaje do odbioru. |
| AA26-05 | PASS | PASS | Parametry m,n, λ zespolone; H_1 i M określone w tezie, rozszerzenie M jest R-liniowe i różnowartościowe. Własność grupowa wynika z wyznacznika i macierzowego sprzężenia hermitowskiego; obraz SU(2) pełny. P, R_q oraz q jednostkowy jawnie ustalone. |
| AA26-06 | PASS | PASS | sigma(q)=R_q, jądro ±1, pi∘M=Ad_P∘sigma; -P w SO(3) daje to samo sprzężenie. h,r,u jednostkowe. Homomorfizm O→S_3 permutuje nieukierunkowane osie, jądro czterech zmian znaków. Modele kwaternionowe są sprzężone z grupami macierzowymi przez M i podniesienie -P. |
| AA26-07 | PASS | PASS | Definicje przywiedlności, imprymitywności i prymitywności; C[X,Y]_d z zerem, działanie przez h^{-1}, χ homomorfizm. Orbita niepusta skończona, funkcjonały C-liniowe, jednorodność i typ F; Dic_n z osiami współrzędnych; identyfikacja Sym^d((C²)^*) z wielomianami poprzez jednomiany. |

Dodatkowe korekty lokalne: AA-25 globalna konwencja macierzy jednostkowych, pełny stabilizator T i O, współrzędne jednorodne. AA-26 macierz I_3 w rachunku polaryzacji, doprecyzowanie równania dla wszystkich k i grupy SU(2), typ F. Nie naliczono nowych pierwotnych zgłoszeń. Pierwszą próbę zapisu AA-26 zatrzymała konserwatywna bramka sekwencji środowisk, ponieważ dodano macierze smallmatrix. Nie wykonano wadliwego zapisu; ponowna kontrola zachowała pełną sekwencję pozostałych środowisk, a każde nowe smallmatrix jest zbilansowane.

Kontrola źródłowa odsyłaczy:
- TR-02: chapters/pl/representation_theory/02-lemat-schura-charaktery-i-ortogonalnosc.tex, blob 5b9d126cab593842c802073f5c3b501912bbc695, etykieta aa:tw:characters-basis. Twierdzenie dotyczy bazy charakterów nierozkładalnych zespolonych grup skończonych; książka AA importuje representation_theory.
- DA-09: chapters/pl/differential_algebra/09-trzeci-przypadek-kovacica-i-skonczone-grupy-galois.tex, blob cd7f029141563e040410b8cc56381a50992a7047, etykiety aa:ch:kovacic-finite-groups i aa:def:kov3-primitive; książka AA importuje differential_algebra.
- LA-27: chapters/pl/linear_algebra/27-grupy-pin-spin-i-spinory.tex, blob 172b74611e1607b8735286eabf841f19b17b2b60, etykieta prz:lin31-spin3. Skorygowano tekst AL-26 na AL-27; kwalifikowany cel LA-27 pozostawiono. Nie wykonano resolvera i kompilacji.

Kontrola końcowa wspólnego ref: 31 etykiet (13+18) zachowanych, sekwencje wszystkich dotychczasowych środowisk zachowane z dodatkowymi smallmatrix; wszystkie begin/end zbilansowane. Nowy cel aa:def:pgl2-projective istnieje w AA-25. Nie ponawiano rachunków historycznych, E3/DG-01 ani 2+1/1+1. Nie zmieniano manifestów, rejestrów formalnych ani nie uruchamiano CI/PDF.

Bilans całego etapu napraw: 145/145 pierwotnych zgłoszeń (134 tylko S3, 11 R3+S3), 26/26 rozdziałów z lokalnym odbiorem napraw. Nie jest to formalny pełny DK-01. Następnie zbiorcze rozliczenie techniczne: uzgodnienie blobów i historycznych dowodów odbioru w obu rejestrach (w szczególności AA-17,25,26), manifest, odsyłacze/aliasy, CI i PDF. Nie ponawiać zakończonych audytów matematycznych; rozliczyć ewentualne dodatkowe zgłoszenia techniczne osobno.
