# LIE-10 — piąta partia stabilizacyjna (08.12.2026)

Odczyt przypięty do 163977b0aed834df7a8853d7c7d0b3b58f84ec9e; źródło chapters/pl/lie_algebras/10-reprezentacje-wagi-najwyzsze.tex, blob 6acaf291bdbf941ce699c1afdfc920d43e271e8f, bez zmian. Aktywny przydział LIE-owner potwierdzony. Standardy, plan i rejestry odczytane; różnica od poprzedniego zapisu dotyczy tylko centralnego raportu AA-02–04, bez wpływu na LIE.

## Drugi czysty odczyt dowodu 2

aa:tw:lie-weight-reflection — PASS 2/2 po ostatniej korekcie.

- Hipotezy: K algebraicznie domknięte charakterystyki zero, g niezerowa skończenie wymiarowa półprosta, h maksymalna toralna; wybór bazy i normalizowanych generatorów zgodny z LIE-04 i LIE-06. V może być zerowe, lambda dowolny funkcjonał z h*, niekoniecznie waga.
- Rozkład h=Kh_i⊕ker(alpha_i) wynika z alpha_i(h_i)=2; składowe funkcjonału względem tego rozkładu jednoznaczne. W_eta jest podprzestrzenią V (przecięcie jąder operatorów t-eta(t)I), a komutatory z t w ker(alpha_i) znikają dla wszystkich trzech generatorów. Zatem ograniczenie jest reprezentacją trójki sl2. Dla W_eta=0 obie przestrzenie wagowe są zerowe; w szczególności obejmuje V=0.
- Dla W_eta niezerowej stosowalne jest aa:tw:sl2-complete-reducibility. Każdy L(m) ma symetryczne widmo m-2j dla 0≤j≤m (j odpowiada m-j); charakterystyka zero daje różność wartości dla różnych j. Równość krotności obejmuje a=0, wartości spoza widma i dowolną sumę prostą składników. Nie używa się pełnej redukowalności g.
- Obie przestrzenie wagowe identyfikuje się z przestrzeniami własnymi h_i na W_eta: zgodność ograniczenia do h' i wartości na h_i wystarcza do równości funkcjonałów na całym h. s_i zachowuje eta, zmienia znak wartości na h_i; jest K-liniową inwolucją. Każdy element grupy generowanej przez te inwolucje jest skończonym iloczynem generatorów, więc równość wymiarów przechodzi na całą grupę, również gdy wymiar jest zerowy.
- Identyfikacja grup: aa:cor:lie-root-reflection daje permutowanie Phi przez s_i; aa:tw:lie-root-realization identyfikuje odpowiadające odbicia w modelu rzeczywistym. Zastosowanie aa:tw:weyl-chambers do skończonego układu z bazą obrazów alpha_i ma właściwe hipotezy. Korzenie rozpinają obie przestrzenie (nad K przez aa:lem:lie-simple-root-basis), więc oba homomorfizmy do grup permutacji korzeni są różnowartościowe. Zgodność permutacji generatorów daje identyczność obrazów po identyfikacji zbiorów korzeni. Nie utożsamiamy ciała K z podciałem R. Uzupełnione uzasadnienie kompletne i bez cyklu.
- R3 PASS: wszystkie hipotezy, przypadki zerowe, odwracalność s_i, identyfikacja i konkluzje uzasadnione. S3 PASS: dziedzina i przeciwdziedzina s_i, typy lambda, eta i W_eta, zakres indeksu i, wartości a i oba modele są jawne. Terminologia i notacja nie wymagają korekt.

## Stan

Dowody 1,3,4 po 2+1; dowód 5 zachowany historycznie i uzgodniony; przykład po 1+1. Nie ponawiano ich odczytów i regresji. R3/S3 dla pozostałych jednostek zachowane na identycznych źródłach na podstawie raportu 03; brak nowego nieprzejrzanego zakresu DK-01.
Zależności zgodne: LIE-01 b7c0d58b4fd43c8f4153a76b6f66a038e907389a; LIE-02 fcf00aa41c4eb011088e651b45d6ccfa54215125; LIE-04 3e2a5f60f2b4a3abffeff8e221013125df8563a9; LIE-05 7316c39e9fb5d1f93f24a03157fad02509676d0c; LIE-06 ee6d0d9bab3a6159adfc713b98807fda5e1731a3.
20/20 różnych celów ref jednoznacznych w odczytanych źródłach, 10 etykiet, środowiska zrównoważone. Brak lokalnego checkoutu wykonawczego: ręczne odczyty i kontrola statyczna JS, bez pełnego skanera/coverage gate/P2. Nie zlecano dodatkowego CI. Manifest, CI/PDF i formalne E3/DG-01 otwarte. Brak porównywalnego pomiaru czasu.

Następnie: odrębny sceptyczny odbiór dowodu 2, domknięcie merytoryczne rozdziału i aktualizacja manifestu; następnie odbiór techniczny. Bez powtarzania odebranych jednostek.
