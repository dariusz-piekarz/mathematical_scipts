# DA-17 — zamknięcie pierwszej stabilizacji i drugi odczyt sekcji 1–3 (09.12.2026)

DA-owner. Aktualny, niezmieniony blob 2f5434630541e34afff457c39617b2fc523f4ca7, 1436 wierszy, 24 etykiety, 13 bloków proof. Odczytano AGENTS, standardy, plan, rejestry i raport part-02. Terminologia zaktualizowana do blobu 4a03c6c7db8f207aebe266e76f1f2d302bec9669; nowe reguły dotyczące macierzy stowarzyszonej, interpolacji, rozwłóknienia i notacji miary nie wymagają zmian DA-17. Liczby dualne są dopuszczonym polskim terminem, nie angielskim rzeczownikiem „dual”.

## Lokalny odczyt dziesięciu zmienionych grup sekcji 4–6 (pierwsza runda)
| Grupa repair-audit-02 | R3 | S3 | Kontrola |
|---|---|---|---|
| 2 | PASS | PASS | Dla LB stałe B na mocy wcześniejszego wniosku; Gal_LB w notacji Brouette–Point 3.1, tw.3.21 i Notation 3.22, jedna realizacja dla pośrednich ciał, przedłużenie ustala Ω i zgadza się na generatorach L,B. |
| 3 | PASS | PASS | H gładka zamknięta podgrupa, H(C) podgrupa, przeciwobraz przez φ i stabilizator F są podgrupami. |
| 5 | PASS | PASS | Normalność schematowa zapewnia normalność H_F(B), usnopowienie fppf i reprezentowalność jawnie cytowane. Kwestia kanoniczności realizacji do sceptycznego odczytu. |
| 7 | PASS | PASS | F różniczkowe; bazy S i T algebraicznie niezależne, rozłączne, L algebraiczne nad K(S∪T); skończoność z wymiaru G. |
| 9 | PASS | PASS | GL_n określona przed twierdzeniem; zamknięte zanurzenie implikuje afiniczność; kierunek odwrotny z ALG-20. |
| 11 | PASS | PASS | Typ przestrzeni stycznej i zmiana skalarów; redukcja liczb dualnych, D zeruje C, iloczyn w jądrze odpowiada sumie. |
| 12 | PASS | PASS | e_g i δ_g określone na A⊗F; F-liniowość i Leibniz względem e_g; prawa translacja, Ad odwracalne. |
| 15 | PASS | PASS | (Y+εDY)Y^{-1}=I+ε(DY)Y^{-1}; zgodność DY=AY; korekta składu nie zmieniła rachunku. |
| 19 | PASS | PASS | Wyróżnik, nierozkładalność, Jacobian w O, rodzaj 1; x−a albo y parametrem, w O s parametrem i ω=−2ds+s dw/w. Algebraiczność prawa grupowego jawnie cytowana, lokalizacja Silverman III.3.6 z poprzedniego odczytu; brak pełnego PDF pozostaje odnotowany. |
| 20 | PASS | PASS | Du≠0 daje v≠0, równanie logarytmiczne i brak nowych stałych; Du=0 daje u∈C przez algebraiczną domkniętość C i P(u)=0. |

Pierwsza stabilizacja 37/37, bez edycji źródła. Zachowano 27 poprzednich czystych odczytów.

## Druga stabilizacja sekcji 1–3 — niezależny odczyt
| Grupa repair-audit-01 | R3 | S3 | Kontrola drugiej rundy |
|---|---|---|---|
| 1 | PASS | PASS | K różniczkowe char.0, wspólne D, stałe są podciałami, założenie o C od sekcji 3. |
| 2 | PASS | PASS | Przecięcie niepustej rodziny, K⟨∅⟩=K, zamknięcie na D poprzez wszystkie pochodne i regułę ilorazu. |
| 3 | PASS | PASS | Identyczność, składanie, odwrotność zachowują bazę i D; typy obu zbiorów odwzorowań. |
| 4 | PASS | PASS | κ przekracza moc K i N, typ realizowalny przez QE i zwartość, nasycenie realizuje generatory, jądra ewaluacji dają zanurzenie; silna jednorodność dla F o mocy <κ. Wyniki modeloteoretyczne jawnie zewnętrzne. |
| 5 | PASS | PASS | Algebraiczne przedłużenie D, q'(a)≠0 char.0, p(X)=DX=0; rozwiązanie w U daje pierwiastek w Ω. |
| 6 | PASS | PASS | Pierścień sum iloczynów w U, zawiera oba ciała, ciało ułamków jest najmniejszym wspólnym nadciałem; stabilność D. |
| 7 | PASS | PASS | Minimalność liczby wyrazów, przypadek s=1, normalizacja f_s, różniczkowanie, niezależność; iterowana uniwersalność przez End(V), iniekcja μ, kierunek odwrotny przez współrzędne bazy. |
| 8 | PASS | PASS | B między C_F i Ω, p/q, niezależność u_i nad Ω przez μ, q≠0, z=p_i/q_i∈B. |
| 9 | PASS | PASS | Dwa warunki silnego zanurzenia zgodne z definicją Kolchina, każdy σ nad K, skończone generowanie. |
| 10 | PASS | PASS | Prop.9 Kolchina przytoczona w Brouette–Point s.5, bez algebraicznej domkniętości C. |
| 11 | PASS | PASS | (1)→(2) przez brak nowych stałych; (2)→(1),(3); τ^{-1} pozwala odwrócić inkluzję przy τ(Ω)=Ω. |
| 12 | PASS | PASS | C algebraicznie domknięte od sekcji 3; ustalone L/K w 3–4, nie utożsamia się L z σ(L) ani C z Ω. |
| 13 | PASS | PASS | Obie grupy automorfizmów nad odpowiednimi bazami; KΩ⊆LΩ. |
| 14 | PASS | PASS | C_{KΩ}=C_{LΩ}=Ω przez wcześniejszy wniosek. |
| 15 | PASS | PASS | σ(L)=L', C_{L'}=C, μ iniektywne dla obu, σ⊗id i odwrotność, ψ zachowuje D, wzór na ułamki, reprezentant, jedynka, surjekcja, unikalność. |
| 16 | PASS | PASS | Działanie przez transport z grupy automorfizmów; poprawny neutralny i odwrotny, bez nielegalnego składania zanurzeń. |
| 17 | PASS | PASS | j jest homomorfizmem z jednoznaczności, iniekcja przez ograniczenie, obraz stabilizatorem L. |

Druga stabilizacja 17/37; bez zmian tekstowych. Pozostałe 20 grup do odczytu w drugiej rundzie. 
Zależności 7/7 zgodne: DA-01 c0d502ae1e1295121ed1b18bbe9ee745d37f6886; DA-02 7b5a9bef7ad0ae3dda5a2fecd7638ca2c7b6b539; DA-05 727df7ec9ed0345022bdb511849dd683b7688179; AA-18 e7569717f17b0b5c40307406b5f783a444989aa4; ALG-19 cf28b282a59d8fd69a521ee7f6c4c79951541b5b; ALG-20 fc65b9d0f923fb72920b8bca571918910ebe99da; ALG-04 ae439f8c70f08db07b339bf94118b71202a7ca52.
Źródło ponownie odczytane z obrazów stron 5 i 13 https://arxiv.org/pdf/1512.05998 (Brouette–Point, definicja, Prop.9, Notation 3.1, tw.3.21, Notation 3.22, Cor.3.23). Oryginał Kolchina i pełna strona Silvermana nieodczytane. Nie zaliczamy sceptycznego odbioru ani formalnych R3/S3, E3/DG-01. Pełny grep archiwów, resolver, CI/PDF otwarte. Bez aktywacji i nowych przykładów. Następnie drugi odczyt sekcji 4–6, potem sceptyczny odbiór. DA-16 technika odrębna.
