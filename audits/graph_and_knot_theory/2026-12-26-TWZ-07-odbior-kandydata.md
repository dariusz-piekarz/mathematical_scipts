# TWZ-07 — wielomian Jonesa i nawias Kauffmana

Nieaktywny kandydat, blob
`9040863461aeb15a779c34de4c6062eb0e4bac04`.
GW-18, blob 5331b0ff7cbe10228c3ea1ab0bec0bab3fe57412,
linie 2232–2559. 2 stare etykiety, 6 nowych,
4 bloki dowodowe, 3 rozbudowane przykłady, 1
historyczny TikZ. GW-19 zachowujemy w całości
dla TWZ08, gdzie metoda grafowa powiąże
nawias z Taitem/Tutte'em. Dodano dwupasmowe
domknięcia, pełny rachunek Jonesa ósemki oraz
sumę rozłączną, spójną i zmianę orientacji.

M1: konwencja wygładzeń A i B zgodna
z TWZ02 (górne NW→SE przy orientacjach
w dół, det(pod,nad)>0, A pionowe).
Rozwinięcie po 2^n stanach daje
jednoznaczność i niezależność kolejności
rozwijania; stan całkowicie wygładzony
ma co najmniej jeden okrąg. RI:
A delta + A^{-1} = -A³,
A^{-1} delta + A = -A^{-3}.
RII przez e²=delta e, b b^{-1}=1,
RIII z relacji e1e2e1=e1 i e2e1e2=e2;
jawne rozwinięcie b1b2b1 symetryczne.
Sześć możliwych porządków wysokości,
wykluczenie cyklicznych trójek,
cztery mieszane relacje przez przemnożenie
relacji warkoczowej i odwrócenie,
plus oba jednakowe znaki.
Zgodność lokalnych relacji po dowolnym
zamknięciu. Normalizacja przez skręt
anuluje RI, RII i RIII zgodnie z TWZ02.
Parzystość s0≡r+c mod2, w≡c mod2,
stan orientowany daje wykładniki
-2w+2(s0−1)≡2(r−1) mod4.
Zmiana wygładzenia zmienia liczbę
okręgów o 1 (pozostała część diagramu
w uzupełniającym dysku sfery łączy
końce bez przecinania). Reszta mod4
jest stała, więc po podstawieniu
t=A^{-4} całkowite potęgi dla r
nieparzystego, połówkowe dla parzystego.
Relacja skein: obliczono trzy
normalizacje z w0, po przemnożeniu
A^4 i A^{-4} anulują się składniki B,
pozostaje (A^{-2}−A²)f_0.

M2: odbicie zamienia A↔A^{-1}, skręt
zmienia znak, więc t↔t^{-1}.
Trójlistnik: b³=A³1+(A−A^{-3}+A^{-7})e,
domknięcie daje -A^5-A^{-3}+A^{-7},
w=3, wynik t+t³−t⁴; lustrzane różne.
Dla m>=1 be=-A^{-3}e, rekurencja
a_{m+1}=A^{m-1}−A^{-3}a_m i wzór
sumacyjny sprawdzone indukcyjnie.
Hopf dodatni daje -t^{1/2}−t^{5/2}.
Fig8 warkocz (sigma1 sigma2^{-1})²:
B=1+x e1+y e2+e1e2, xy=1 i delta=−(x+y).
Kwadrat: e1/e2 współczynniki 3x+x²delta,
3y+y²delta, e1e2 ma 4+(x+y)delta,
e2e1 ma 1. Zamknięcia 1, e1/e2,
e1e2/e2e1 dają odpowiednio 3,2,1
okręgów. Nawias S⁴−5S²+5, w=0,
V=t²−t+1−t^{-1}+t^{-2}, bez
nieuzasadnionego wniosku o amfichiralności.
Sumę rozłączną rozpisano przez pary
stanów, dodatkowe delta i addytywny
skręt. W sumie spójnej dokładnie dwa
okręgi przy łukach zostają sklejone
(korekta liczby okręgów o −1), skręt
addytywny. Zmiana orientacji jednej
składowej: w'−w=−4 suma lk z TWZ03,
daje t^{-3 ell}; wszystkich składowych
równocześnie nie zmienia skrętu.

DG-01 dwa przejścia: dziedziny/pierścienie,
stany, konwencja znaków i polaryzacja
wygładzeń, typy splotów i warkoczy,
niepustość diagramów, składanie
diagramów i normalizacja, wykładniki.
R3/S3/E3: zachowanie obu etykiet,
wszystkie odsyłacze lokalne rozwiązane,
brak całek; notacja sumy rozłącznej sqcup.
test_twz07_jones.py niezależna enumeracja
stanów z klasami końców i pętli:
12 RII, 6 RIII, 3 konkretne wielomiany,
1364 słowa (odbicie i parzystość),
10 rekurencji dwupasmowych PASS.
Kompilacja skumulowana 44 strony,
SHA256 7aac1c22f22a42da3f36b7fb13582e6f1b6745388a1f579c5aabc720a10ed38b,
bez ostrzeżeń i overfull. Obejrzano
5 nowych stron, historyczny schemat
skrzyżowania i wygładzeń poprawny.
Nie wysyłano częściowego PDF.
