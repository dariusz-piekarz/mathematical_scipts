# LIE-23 — pierwsza czysta stabilizacja (09.12.2026)

Właściciel: LIE-owner. Review_id LIE-23-stabilization-01-2026-12-09. Pełny odrębny odczyt aktualnego poprawionego źródła 55eb1f8f906537fff9da123b64d11c8288cd308c: 5/5 sekcji, 19/19 jednostek etykietowanych, 18/18 dowodów, tekst ciągły. Brak koniecznych poprawek. TeX bez zmian. Pierwsza stabilizacja 1/2.

| Etykieta | R3 | S3 | Kontrola |
|---|---|---|---|
| lie:lem:killing-automorphism-invariance | PASS | PASS | ad_{F(x)}=F ad_x F^{-1}; ślad jest określony nad K przed użyciem, sprzężenie iloczynu i ślad; nie wymaga półprostoty. |
| lie:def:cartan-involution | PASS | PASS | Aut_R, θ²=id, Bθ rzeczywista dwuliniowa; symetria z κ(θx,y)=κ(x,θy); dodatniość i przypadek zerowy. |
| lie:prop:cartan-decomposition | PASS | PASS | Obie projekcje ± poprawne; przecięcie zero; mnożenie znaków nawiasu; κ(k,p)=−κ(k,p), obie określoności; p podalgebrą wtedy i tylko wtedy gdy nawias zerowy. |
| lie:prop:cartan-adjoint | PASS | PASS | T* względem Bθ; κ([x,y],w)=−κ(y,[x,w]); znak w θ(−[θx,z]); skrajne przypadki θx=±x. |
| lie:cor:cartan-negative-killing | PASS | PASS | B_id=−κ; dodatniość κ na p wyklucza p≠0 przy ujemnej κ. |
| lie:lem:automorphism-eigenspace-bracket | PASS | PASS | AL-14 nad R/C; normalność i rzeczywistość λ z hermitowskości; odwracalność; nawias w V_{λμ} także gdy iloczyn poza widmem. |
| lie:thm:spectral-automorphism-powers | PASS | PASS | Ortogonalny rozkład daje jednoznaczne operatory; samosprzężoność z realnych współczynników, dodatniość P_t; reguły potęg i S²; zachowanie nawiasu również gdy λμ poza widmem; P²=A*A i AL-15. |
| lie:lem:spectral-automorphism-involution | PASS | PASS | AJ=JA^{-1}; dla każdego λ wybór niezerowego x; J(Vλ)=V_{1/λ}; realność współczynników pozwala na antyliniowość J; złożenia liniowe. |
| lie:prop:compact-conjugation-adjoint-automorphism | PASS | PASS | Q=τF^{-1}τ zespolony automorfizm; Hτ(Fx,y)=Hτ(x,Qy); jednoznaczność F*, nie wprowadzono sprzężonego operatora antyliniowego. |
| lie:lem:commuting-compact-conjugation | PASS | PASS | A=στ, A^{-1}=τσ, A*=A; σ,τ odwracają potęgi P; τ'=FτF^{-1} jest zwarte przez transport formy Killinga; τ'=Pτ; oba iloczyny σ τ' i τ' σ dają S. |
| lie:thm:cartan-involution-existence | PASS | PASS | Półprostota zespolenia, zanurzenie i σ, wybór τ z LIE-22; τ' zachowuje punkty stałe σ; ograniczenie jest automorfizmem rzeczywistym i Bθ=Hτ' na a. |
| lie:thm:cartan-compact-conjugation-correspondence | PASS | PASS | θ_C i σ komutują; τ=θ_Cσ; rozwinięcie Hτ poprawne znaki, część urojona zerowa z symetrii Bθ; oba kierunki i odwrotność; k⊕ip nad R. |
| lie:thm:cartan-involution-conjugacy | PASS | PASS | B1(x,Ay)=B2(x,y) dla A=θ1θ2, samosprzężoność i dodatniość; θ1Aθ1=A^{-1}, F=A^{-1/2}; właściwa kolejność czynników. |
| lie:cor:cartan-decomposition-dimensions | PASS | PASS | F przenosi obie przestrzenie własne bijektywnie; diagonalna postać ±1; maksymalne wymiary przez injektywność rzutów i sygnatura (n+,n−). |
| lie:thm:compact-real-form-conjugacy | PASS | PASS | Hτ(z,A^{-1}w)=Hσ(z,w), λ^{-1}>0 z wektora własnego; A dodatni, P=A, τ'=Aτ=σ; F=A^{1/2} i transport punktów stałych. |
| lie:prop:real-form-from-compact-involution | PASS | PASS | η_C komutuje z τ; σ_η sprzężenie; u_+⊕i u_- suma rzeczywista i forma półprosta; θη=τ|aη=η_C|aη. |
| lie:thm:real-form-compact-involution-existence | PASS | PASS | Komutujące τ0, transport przez F, σ' komutuje z τ; E=σ'τ jest liniowy i inwolutywny; η=E|u, E=η_C, punkty stałe. |
| lie:thm:real-form-compact-involution-classification | PASS | PASS | Oba kierunki; f transportuje B i θ, korekta przez Q; F=Φ_a2 (f1)_C Φ_a1^{-1}; transport konkretnych σ przez jednoznaczność punktów stałych; zgodność η_C przez rozpinanie; F zachowuje τ i ogranicza się do G. |
| lie:cor:real-simple-classification-reduction | PASS | PASS | Odpowiedniość ideałów i nieabelowość; dwa rozłączne przypadki; izomorfizm zespoleń przenosi prosty składnik na prosty składnik; oba kierunki kryterium ograniczenia skalarów. |

Tekst ciągły 6/6: wstęp i konteksty G1–G5, R3/S3 osobno PASS: ciała, typy algebr i endomorfizmów oraz składanie; rzeczywista półprosta a i κ; ogólna l z iloczynem skalarnym h; zwarte sprzężenie; relacja sprzężoności przez automorfizm; ustalona g,u,τ i identyfikacja zespolenia. Nie ma odrębnych przykładów. Zachowano zakres redukcji klasyfikacji, nie pełne tablice klas inwolucji.

Zgodność 4/4 bezpośrednich zależności z audytem naprawczym na drzewie 8af0fee1bda3ae75c64ee9064c089ad7b535b02b:
- `chapters/pl/lie_algebras/03-polproste-algebry-liego-forma-killinga-i-kryteria-cartana.tex`: 62c47b460862349d6fae32fa07697839883cb791
- `chapters/pl/linear_algebra/14-wartosci-wlasne-diagonalizacja-i-twierdzenie-spektralne.tex`: 38b59ecd39ae7f09516d79fa3bb283cba368c11e
- `chapters/pl/linear_algebra/15-rozklady-macierzy.tex`: b499617f174ee6ddab712ca76043b1c55a67c90e
- `drafts/pl/lie_algebras/22-zespolenie-i-formy-rzeczywiste.tex`: 3581d3b675c49809f6590b6f228e3fc5ba1f09fe
Poprzednia kontrola 34/34 różnych celów odsyłaczy i 20 etykiet zachowuje ważność na tych samych wejściach. Bez powtarzania odebranych zależności. Nie wykonano pełnego resolvera, P2, CI/PDF, pełnego skanu historii, aktywacji ani formalnych E3/DG-01/DK-01. Następnie druga czysta stabilizacja i sceptyczny odbiór.
