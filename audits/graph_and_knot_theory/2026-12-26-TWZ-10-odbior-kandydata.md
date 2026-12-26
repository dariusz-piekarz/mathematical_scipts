# TWZ-10 — warkocze i domknięcia

Nieaktywny kandydat, blob
`c4aef05d4a8c77cfd8f0da17c756031cd861eae0`.
GW-18, blob 5331b0ff7cbe10228c3ea1ab0bec0bab3fe57412,
linie 2560–2730, 2 stare etykiety, 8 nowych,
5 dowodów, 2 przykłady, 2 TikZ (historyczne
domknięcia i nowy schemat stabilizacji).
Dodano konfiguracje, ciąg dokładny i grupę
czystą, abelianizację, precyzyjny licznik
składowych, kryterium Markowa i przykład
konstrukcji przez ślad diagramowy.

M1: geometria gładkich warkoczy z punktami
q_i=(i,0), prosty kołnierz przy końcach daje
gładkie sklejanie. Rzut jednej współrzędnej
i czasu, odczyt kolejnych skrzyżowań.
W dowodzie prezentacji Artina używa się
klasyfikacji zdarzeń ogólnego położenia;
jawnie zaznaczony przyjmowany krok
transwersalności. Zamiana niezależnych
skrzyżowań komutuje, styczność daje
parę odwrotną, trzy pasma dają relację
Artina i mieszane warianty z TWZ07.
RI niemożliwy w monotonicznym rzucie.
F_n do C_n nakrycie przez rozłączne dyski
i permutacje; pętla podnosi się do
uporządkowanych ruchów, wygładzanie
możliwe z dala od przekątnej przez
zwartość i dodatnie odstępy. Homotopie
względem końców odpowiadają izotopiom
wykresów. Konkatenacja i odwrócenie
czasu, warkocz stały; grupa.
P_n dokładnie klasy z zamkniętym
podniesieniem. Rzut nakrycia iniektywny
na pi1, konwencja czytania najpierw
alfa, potem beta daje pi_ab=pi_b∘pi_a,
więc homomorfizm mu=pi^{-1} przy
zwykłym składaniu permutacji; jądro
P_n i surjektywność z sąsiednich
transpozycji. Dodanie pasma możliwe
po zwężeniu ruchu punktów bez zmiany
końców; usunięcie wyróżnionego pasma
z izotopii dowodzi iniektywności.
Abelianizacja: relacje Artina
identyfikują sąsiednie klasy,
suma wykładników daje epimorfizm
na Z, stąd generator nieskończonego
rzędu. B1 trywialna, e=0. Skręt
standardowego domknięcia to e.

M2: domknięcie łączy koniec na 1
z początkiem na 0 w tym samym położeniu
bez dodatkowych skrzyżowań.
Cykle permutacji dokładnie odpowiadają
składowym przez śledzenie pasm.
Twierdzenia Alexandera i głęboką
implikację Markowa przyjmujemy z
klasycznej literatury Birman;
zakres dowodu wyraźnie wskazany.
Sprzęganie przesuwa przekrój
zamkniętego warkocza, a stabilizacja
dodaje lokalny skręt w domknięciu,
oba znaki pokazane na schemacie
(dla ujemnego zamiana wysokości).
Kryterium dla dowolnego zbioru wartości:
surjektywność domknięć (Alexander)
i dokładnie generujące równoważność
operacje Markowa dają niezależność
od reprezentanta. Obydwie stabilizacje
są koniecznymi oddzielnymi warunkami.
Ślad diagramowy T_n(xy)=T_n(yx)
z cyklicznej zmiany przekroju.
Dodanie prostego pasma daje
delta T_n(x), a dołączenie e_n
wydłuża łuk domykający bez dodatkowej
pętli, daje T_n(x). b_n i b_n^{-1}
wstawione liniowo: A delta+A^{-1}
=-A³, A^{-1}delta+A=-A^{-3}.
Normalizacja (-A³)^{-e} anuluje oba
czynniki; sprzęganie zachowuje
ślad i e, kryterium Markowa daje
Jonesa zgodnie z TWZ07.

DG-01 dwa przejścia: dziedziny
przestrzeni konfiguracji i projekcji,
ustalone końce, smooth approximation,
iniektywność nakrycia i iota,
konwencja permutacji i mnożenia,
zakres twierdzeń klasycznych,
typy funkcjonałów, dwa znaki
stabilizacji. R3/S3/E3:
zachowanie etykiet, brak nieokreślonych
lokalnych odsyłaczy i całek.
Nie kopiuje ogólnej teorii konfiguracji
na grafach z TGRF20, tylko jej
szczególny przypadek płaszczyzny.
test_twz10_markov.py: niezależna
enumeracja stanów z TWZ07,
101 słów, 370 sprzężeń,
202 stabilizacje obu znaków PASS;
liczby składowych i parzystość
wykładników także kontrolowane.
Kompilacja skumulowana 72 strony,
SHA256 72853e8d7ffbbf371bd3f1474de6824ee27f292e83fae1338832993bc3999cf7,
bez ostrzeżeń i overfull. Wszystkie
5 nowych stron obejrzane, poprawny
schemat stabilizacji i domknięcia,
bez wysyłania częściowego PDF.
