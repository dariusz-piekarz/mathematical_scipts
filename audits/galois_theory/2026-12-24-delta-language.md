# TG01–21 — rewalidacja delty językowej

Porównano dokładnie `pre-global` i `final-final` (21 źródeł, diff 2308 wierszy, 451 dodanych/zmienionych wierszy), wraz z kontekstem zmian oraz kwerendą wielowierszową nazwisk. Nie ponawiano matematyki niezmienionych fragmentów; źródła bez edycji.

## Pozostałe konkretne poprawki (wiersze w final-final)

**Obowiązkowe / precyzja:**
- TG05:278 `Ciało $K'_0/K$ jest skończonym rozszerzeniem Galois` — obiekt po lewej to rozszerzenie, nie ciało: usunąć słowo „Ciało”. W 338 pozostała `surjekcję` → `suriekcję` dla zgodności z pozostałym tomem.
- TG07:52–54 pierwotna usterka pozostała: `W definicji najmniejszej wspólnej wielokrotności musi występować element $h_p\in H$` → `Z definicji najmniejszej wspólnej wielokrotności wynika, że istnieje element $h_p\in H$`.
- TG10:228 `Stopień dwa nad $\mathbb F_2$` → `Wielomiany drugiego stopnia nad $\mathbb F_2$`.
- TG11:88–89 `tę podpisaną współrzędną` → `tę współrzędną ze znakiem` (kalka).
- TG14:346–347 `jego wyróżnik wynosi $5$, niebędące kwadratem liczby wymiernej` → `jego wyróżnik jest równy $5$, a ta liczba nie jest kwadratem liczby wymiernej`.
- TG15:589–590 `$\sigma(A)=A$, a jej indukowany automorfizm $A/pA$ jest automorfizmem Frobeniusa` → `$\sigma(A)=A$, a indukowany przez niego automorfizm $A/pA$ jest automorfizmem Frobeniusa`; wciąż pozostał błędny zaimek „jej”.
- TG18:387–388 `każdy ułamek w $b$ po potęgowaniu Frobeniusa należy do $K$` → `każdy element $K(b)$ po podniesieniu do $p$-tej potęgi należy do $K$` (pełne określenie operacji).
- TG19:341–342 `$L_n/K$ jest\nGalois jako ciało rozkładu` → `$L_n/K$ jest rozszerzeniem Galois jako rozszerzenie przez ciało rozkładu rozdzielczego wielomianu` lub prościej `$L_n/K$ jest rozszerzeniem Galois, gdyż $L_n$ jest ciałem rozkładu rozdzielczego wielomianu`.
- TG19:343–345 `$x\mapsto x^q$, jest bijektywny: z różnowartościowości Frobeniusa i istnienia pierwiastka $X^q-a$ w $L$` → `$x\mapsto x^q$, jest bijektywny, ponieważ endomorfizm Frobeniusa jest różnowartościowy, a wielomian $X^q-a$ ma pierwiastek w $L$ dla każdego $a\in L$`. Pozostała skrócona nazwa, dodatkowo zdanie bez właściwego orzeczenia po dwukropku.
- TG20:273–274 `$M/K$ jest skończone\nGalois o grupie $G/H$` → `$M/K$ jest skończonym rozszerzeniem Galois o grupie $G/H$`.

**Drobne stylistyczne:**
- TG03:148–149 `Oznaczmy teraz przez $n$ skończony stopień $[L:F]$, i wybierzmy` — zbędny przecinek przed „i”.
- TG13:208 nowa tautologia `Jest to dokładnie definicja wyróżnika z definicji~\ref{aa:def:polynomial-discriminant}` → `Jest to wyróżnik z definicji~\ref{aa:def:polynomial-discriminant}`.
- TG14:373–374 `iloczyn wartości $f(t)$ po trzech pierwiastkach pochodnej` → `iloczyn wartości $f$ w trzech pierwiastkach pochodnej`.
- TG12:328 nowa potoczna forma `wyraz o najniższej potędze $\alpha$ nie może się skasować` → `wyraz o najniższej potędze $\alpha$ nie może zostać zredukowany przez pozostałe wyrazy`.
- TG17:228, TG19:185, TG20:44 i inne zwroty „Rozszerzenie ... jest rozszerzeniem Galois” są poprawne, lecz można uniknąć powtórzenia przez rozpoczęcie od symbolu rozszerzenia. Nie blokują odbioru.

## Rozliczenie wcześniejszych krytycznych zgłoszeń

PASS: TG03:39–40 (zgoda gramatyczna), TG04 (ślad i norma jako odwzorowania na odpowiednie grupy), TG10:262 (odróżnienie klasy od wielomianu), TG11:353–355 (element neutralny abstrakcyjnej grupy), TG13:74 („co najmniej jeden jest niezerowy”), TG15:617 (wyróżnik równy 3), TG16:279 (zaimek „jego” przy ciele rozkładu). Poprawiono też większość skróconych nazw Galois i Frobeniusa, pełne nazwy liczb pierwszych Fermata oraz zdecydowaną większość form surjektywny/injektywny. Zmiany terminologiczne nie naruszyły sensu. Pozostałe wielowierszowe skróty i zaimek wskazane wyżej wymagają lokalnej korekty; nie ma potrzeby ponawiania pełnego audytu.
