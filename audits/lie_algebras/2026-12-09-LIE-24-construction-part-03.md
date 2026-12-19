# LIE-24 — tworzenie grupy 3 (09.12.2026)

Właściciel: LIE-owner. Szkic `drafts/pl/lie_algebras/24-wolne-i-gradowane-algebry-liego.tex`, commit 6adcedf6effc318159c5e5f69fd4325c9710eb06, blob d98ac00592415bed7b53fd96ab507d5552463c57. Grupy 1–2 zachowane bez zmian merytorycznych. Ukończono 3/5 grup.

## Nowy materiał

- Monoid słów W(X), puste słowo, konkatenacja, prefiksy i sufiksy, długość, wielostopień, ścisły porządek leksykograficzny; jawne odróżnienie słów od kombinacji liniowych w T(V).
- Definicja słów Lyndona przez właściwe niepuste sufiksy; lemat konkatenacji u<v: uv<v, uv<vu, uv jest Lyndon. Osobno przypadek właściwego prefiksu v=ut; osobno sufiksy zaczynające się wewnątrz u i v.
- Faktoryzacja Chen–Fox–Lyndon: istnienie przez najmniejszy niepusty sufiks i indukcję, jednoznaczność przez identyfikację ostatniego czynnika z tym sufiksem i indukcję. Nie wymaga przyszłej bazy.
- Standardowy rozkład w=uv: najmniejszy właściwy niepusty sufiks v, faktoryzacja u, sprzeczność z jednoznacznością przy ostatnim czynniku >=v, sprzeczność z minimalnością v przy co najmniej dwóch czynnikach u. Oba czynniki Lyndon, u<v, obie długości dodatnie i mniejsze od długości w.

## R3/S3 przy pisaniu, bez odrębnego odbioru

Jawne typy i zakresy: K, V skończenie wymiarowa, X liniowo uporządkowana baza, W(X), długość, wielostopień, porządek, rodzina słów Lyndona, indeksy i pozycje w słowach. Uwzględniono pusty alfabet, puste słowo, jednoelementową listę, właściwe prefiksy i sufiksy, skończoność zbioru sufiksów. Własności porządku uzasadnione z definicji, w tym przechodniość przez dopełnienie słów symbolem mniejszym od liter. Brak cyklu logicznego z przyszłą bazą Lyndona i wzorem Witta. Nie dodano przykładów.

## Kontrola źródła i zależności

Odczytano zgodne z przeglądem bloby LIE-02, LIE-07, LIE-18, AL-10, AL-11 oraz AA-15 19bf1b22781d3e440d7963e5824959e8530512a3 (aa:def:nc-free-associative, istniejący właściciel monoidu słów w konstrukcji wolnego pierścienia). Ponowna celowana kontrola nazw Lyndon/Chen–Fox w tych sześciu źródłach oraz archiwach 05-algebra-abstrakcyjna(2) i 06-algebra-homologiczna(1) nie wykazała wystąpień; oba bloby archiwów zgodne z przeglądem materiałowym. Nie zastępuje to pełnego semantycznego skanu historii.

Kontrola statyczna źródła: 23 różne etykiety, 12 dowodów, 29 wystąpień ref, 22 różne cele (15 zewnętrznych znalezionych w odczytanych źródłach, 7 lokalnych), zrównoważony stos środowisk. Bez pełnego resolvera, walidatora matematycznego, CI/PDF/P2, aktywacji, zmian rejestrów produkcyjnych i manifestów, DK-01 i formalnych awansów.

Następnie grupa 4 — rekurencyjne nawiasy Lyndona, trójkątność rozwinięć, baza uporządkowanych iloczynów w T(V) i baza L(V) przez PBW. Integracja LIE-18–23 niezależnie.
