# LIE-23 — druga czysta stabilizacja (09.12.2026)

Właściciel: LIE-owner. Review_id LIE-23-stabilization-02-2026-12-09. Drugi odrębny pełny odczyt poprawionego źródła 55eb1f8f906537fff9da123b64d11c8288cd308c: 5/5 sekcji, 19/19 jednostek etykietowanych, 18/18 dowodów, tekst ciągły. Odrębnie sprawdzono kierunki implikacji, zakres hipotez, znaki w rachunku spektralnym i transport przez sprzężenia oraz przez izomorfizm skorygowany w dowodzie klasyfikacyjnym. Brak koniecznych poprawek. TeX bez zmian. Stabilizacja 2/2; sceptyczny odbiór pozostaje osobną fazą.

| Etykieta | R3 | S3 | Kontrola |
|---|---|---|---|
| lie:lem:killing-automorphism-invariance | PASS | PASS | ad_{F(x)}F=F ad_x, więc iloczyn operatorów dołączonych przechodzi przez sprzężenie; ślad nad tym samym K, również dla zera. |
| lie:def:cartan-involution | PASS | PASS | Symetria Bθ nie wymaga dodatniości: κ(θx,y)=κ(x,θy); dwuliniowość i dodatniość z jawnym zakresem. |
| lie:prop:cartan-decomposition | PASS | PASS | Rzuty (id±θ)/2 mają obrazy w odpowiednich przestrzeniach i sumę id; θ[x,y]=εδ[x,y]; przecięcie zero; ortogonalność z niezmienniczości κ względem θ; znaki Bθ na obu składnikach. |
| lie:prop:cartan-adjoint | PASS | PASS | Niezależne przeliczenie: Bθ([x,y],z)=κ(y,[x,θz])=−κ(y,θ[−θx,z]); zatem sprzężony to −ad_{θx}, nie −ad_x dla dowolnego x. |
| lie:cor:cartan-negative-killing | PASS | PASS | Id jest inwolucją dokładnie gdy −κ dodatnio określona; dla innej θ niezerowe p przeczyłoby ujemności κ. |
| lie:lem:automorphism-eigenspace-bracket | PASS | PASS | Samosprzężoność daje normalność w C i rzeczywistość λ z h(Ax,x); odwracalność wyklucza 0; nawet gdy λμ nie należy do widma, (A−λμ id)[x,y]=0 oznacza zerowy nawias. |
| lie:thm:spectral-automorphism-powers | PASS | PASS | Dla każdego t skalary dodatnie i multiplikatywne, sgn multiplikatywny, zachowanie nawiasu na wszystkich parach składników, nie tylko tych z niezerowym nawiasem; P_{−t} odwrotność i S²=id; P²=A²=A*A oraz jednoznaczność pierwiastka w AL-15. |
| lie:lem:spectral-automorphism-involution | PASS | PASS | Z JAJ=A^{-1} wynika AJ=JA^{-1}; J jest bijekcją, więc 1/λ jest wartością własną, a podwójna aplikacja daje równość przestrzeni; dla antyliniowego J wszystkie użyte skalary rzeczywiste. Nie użyto izometryczności. |
| lie:prop:compact-conjugation-adjoint-automorphism | PASS | PASS | Hτ(Fx,y)=−κ(x,F^{-1}τy)=Hτ(x,τF^{-1}τy); złożenie dwóch antyliniowych sprzężeń z F^{-1} jest liniowe i zachowuje nawias. |
| lie:lem:commuting-compact-conjugation | PASS | PASS | A*=τ(τσ)τ=στ, σAσ=τAτ=A^{-1}; F=P^{1/2}, τF^{-1}=Fτ, więc FτF^{-1}=Pτ; σPτ=P^{-1}A=S oraz Pτσ=PA^{-1}=S; zwartość z transportu formy Killinga, bez założenia dodatniości A. |
| lie:thm:cartan-involution-existence | PASS | PASS | Użyto wyłącznie półprostoty zespolenia i istnienia formy zwartej LIE-22; τ' komutuje z σ, więc ograniczenie jest bijektywną inwolucją a; Bθ to rzeczywiste ograniczenie dodatniej Hτ'. |
| lie:thm:cartan-compact-conjugation-correspondence | PASS | PASS | Ponowne rozwinięcie −κ(x+iy,θx−iθy) daje −κ(x,θx)−κ(y,θy)+i(κ(x,θy)−κ(y,θx)); wyraz urojony znika; ograniczenie i antyliniowe rozszerzenie są odwrotne; punkty stałe mają x∈k,y∈p. |
| lie:thm:cartan-involution-conjugacy | PASS | PASS | B1(x,Ay)=B2(x,y) dla A=θ1θ2; B1(Ax,y)=B2(y,x)=B1(x,Ay); dodatniość; θ1A^{1/2}=A^{-1/2}θ1, więc Fθ1F^{-1}=A^{-1}θ1=θ2 dla F=A^{-1/2}. Nie odwrócono kolejności. |
| lie:cor:cartan-decomposition-dimensions | PASS | PASS | F i F^{-1} przenoszą przestrzenie własne; rzut podprzestrzeni dodatniej na p ma zerowe jądro, analogicznie dla ujemnej i k; obie maksymalne wartości osiągnięte, więc sygnatura niezależna. |
| lie:thm:compact-real-form-conjugacy | PASS | PASS | τA^{-1}=σ, stąd Hτ(z,A^{-1}z)=Hσ(z,z); na wektorze własnym λ realne niezerowe, więc λ^{-1}>0. A dodatni z ortogonalnego rozkładu; F=A^{1/2} i FτF^{-1}=Aτ=σ. Kierunek F(u)=v poprawny. |
| lie:prop:real-form-from-compact-involution | PASS | PASS | η_C komutuje z τ przez rozkład u+iu; σ_η²=id; punkty stałe u_+⊕i u_-; τ zachowuje aη, ograniczenie τ=η_C na aη daje θη i wskazane składniki. |
| lie:thm:real-form-compact-involution-existence | PASS | PASS | Dla σ wybór τ0 komutującego, następnie Fτ0F^{-1}=τ; σ'=FσF^{-1} komutuje z τ; E=σ'τ jest liniowy i E²=id; ograniczenie na u przedłuża się z powrotem do E, więc σ'=η_Cτ. |
| lie:thm:real-form-compact-involution-classification | PASS | PASS | G_C komutuje z τ i transportuje σ1 do σ2. Odwrotnie f transportuje Bθ1, zatem fθ1f^{-1} jest inwolucją Cartana; Q sprzęga ją z θ2. Dla f1=Qf zespolenie F transportuje σ1 przez punkty stałe i η1,C przez zgodność na rozpinającej a2; τ=ηj,C σj, więc FτF^{-1}=τ. Dopiero stąd G=F|u; oba kierunki i surjektywność na klasach. |
| lie:cor:real-simple-classification-reduction | PASS | PASS | Każdy rzeczywisty ideał odpowiada stabilnemu zespolonemu, wykluczenie abelowości przez zespolenie; prosty i dwuskładnikowy przypadek rozłączne; izomorfizm dwóch zespoleń przenosi prosty ideał na jeden z dwóch prostych ideałów; odwrotność przez ograniczenie skalarów i rzeczywistą identyczność z algebrą sprzężoną. |

Tekst ciągły: wstęp i konteksty G1–G5 (6/6) osobno R3/S3 PASS. Ciała i typy algebr, operatory i kolejność składania, a i κ, ogólna l i h, sprzężenie zwarte, relacja sprzężoności przez automorfizm, ustalona g,u,τ i identyfikacja zespolenia. Przypadek zerowy i inwolucja identycznościowa dopuszczone, brak rozszerzenia wniosków na dowolną funkcję spektralną i brak nieudowodnionej tezy o wewnętrzności automorfizmu. Nie ma odrębnych przykładów. Zakres klasyfikacji to redukcja do klas inwolucji, nie wyliczenie tych klas.

Zgodność 4/4 bezpośrednich zależności z poprzednią stabilizacją, drzewo 636fbef6a2cb5e0e55dde7ed8faa5c744becf6fc:
- `chapters/pl/lie_algebras/03-polproste-algebry-liego-forma-killinga-i-kryteria-cartana.tex`: 62c47b460862349d6fae32fa07697839883cb791
- `chapters/pl/linear_algebra/14-wartosci-wlasne-diagonalizacja-i-twierdzenie-spektralne.tex`: 38b59ecd39ae7f09516d79fa3bb283cba368c11e
- `chapters/pl/linear_algebra/15-rozklady-macierzy.tex`: b499617f174ee6ddab712ca76043b1c55a67c90e
- `drafts/pl/lie_algebras/22-zespolenie-i-formy-rzeczywiste.tex`: 3581d3b675c49809f6590b6f228e3fc5ba1f09fe
Poprzednia kontrola 34/34 różnych celów odsyłaczy i 20 etykiet zachowuje ważność na tych samych wejściach. Bez powtarzania odebranych zależności, pełnego resolvera, P2, CI/PDF, pełnego skanu historii, aktywacji i formalnych E3/DG-01/DK-01. Następnie sceptyczny odbiór LIE-23 i uzgodnienie rejestru szkicu, a później LIE-24.
