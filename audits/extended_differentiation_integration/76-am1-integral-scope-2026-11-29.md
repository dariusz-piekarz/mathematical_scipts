# AM I — zakres rachunku całkowego po migracji RTPC

Decyzja użytkownika: w AM I pozostają wyłącznie całka Riemanna (równoważnie Darboux) oraz jednowymiarowa całka Lebesgue’a względem miary Lebesgue’a lambda_1. Nie rozwijać w AM I innych teorii całkowania.

Sprawdzono rzeczywisty master AM I na iter6, wszystkie nagłówki i wystąpienia nazw uogólnionych całek w rozdziałach 27–35 i 44. Skrypt `rtpc_am1_cutover.py` wycofuje dokładnie 8 rozdziałów 36–43, zachowuje 36 pozostałych (w tym 44), zabezpiecza etykiety i odsyłacze. Docelowy zakres:

- 29: Riemann/Darboux (obie równoważne konstrukcje), kryteria, rachunek;
- 44: miara i całka Lebesgue’a na prostej, względem lambda_1; wyłącznie podstawy potrzebne do rachunku i twierdzeń granicznych; pełna teoria Lp w TM;
- 28, 30–35: funkcje pierwotne, metody, całki niewłaściwe Riemanna, parametry, zastosowania, funkcje specjalne i kwadratury; nie stanowią nowych teorii całki. Wartość główna Cauchy’ego w 31 jest granicą symetrycznie obciętych całek Riemanna, wyraźnie odróżnioną od całki niewłaściwej, wykorzystywaną w definicji Ei w 34. Zachować jako powiązaną konstrukcję graniczną, nie rozszerzać do teorii całek osobliwych.
- 36–43: całki KH, McShane’a, Denjoya, Perrona, Riemanna–Stieltjesa, Kurzweila–Stieltjesa, rachunek całek cechowanych oraz BV/AC jako odrębne przestrzenie — wycofać po walidacji RTPC; pełne teorie w RTPC. Całki Lebesgue’a–Stieltjesa i ułamkowe również w RTPC, nie w AM I. W rozdziale 44 wzmianka o LS wyznacza wyłącznie granicę zakresu.

Przegląd nagłówków i nazw w zachowywanym bloku całkowym nie wykazał dodatkowej samodzielnej teorii całki. Wartości głównej nie utożsamiać z całką niewłaściwą. Krótkie odsyłacze do RTPC pozostają dopuszczalne. Nie zmieniono aktywnego AM I ani kodu cutover; dokumentacyjny commit nie wyzwala kolejnej kompilacji. Końcowy zakres należy potwierdzić na zmaterializowanym masterze i katalogu po CI.
