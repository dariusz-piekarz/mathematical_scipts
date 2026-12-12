# AT-35 — druga stabilizacja teorii sekcji 5–6

Data 09.12.2026. Baza 06f0dbcc97920f4f0ce23da0c21c3a6c3e786071, blob wejściowy i wyjściowy 22a1e4bb8a69f6e11be085de1e03bc4b8a212e8f. Zakres sekcji 5–6 identyczny bajtowo z ecb04e2241a3c24d54dacb28d0ceff7b9142679a, dla którego zapisano pierwszą stabilizację. Odrębny drugi odczyt 14 jednostek, 6 dowodów; bez zmian.

| Jednostka | R3 | S3 | Kontrola |
|---|---|---|---|
| U35 | PASS | PASS | Komórkowe grupy względne, całkowity stopień, przypadek n=0 i stopnie ujemne. Z dokładności pary wynika delta_{n-1} j_{n-1}=0, więc kwadrat różniczki jest zerowy również dla nieskończonych CW. |
| U36 | PASS | PASS | (X^H)^n=(X^n)^H; morfizm orbit daje komórkowe odwzorowanie par w przeciwnym kierunku, a naturalność łączących zapewnia transformację różniczek. |
| U37 | PASS | PASS | Skończone podkompleksy obejmują obrazy wszystkich sympleksów cyklu i świadectwa relacji; bazowe generatory zgodne przy włączeniach. Wybór wspólnej orientacji dysku dla orbity komórek powoduje znak dodatni przy translacji; ewaluacja u(H) identyfikuje bazę i zachowuje prekompozycję. |
| U38 | PASS | PASS | Iloraz bez mylenia dwóch sumandów; relacje obejmują wszystkie morfizmy i elementy. Dla v:P→P' naturalność daje v_H P(alpha)=P'(alpha)v_K; dla w:N→N' daje w_K N(alpha)=N'(alpha)w_H. Obie reguły zachowują relacje, są addytywne i funktorialne. |
| U39 | PASS | PASS | Przyporządkowanie generatorom N(u)(b) jest biliniowe i respektuje relacje przez N(v alpha)=N(v)N(alpha). Odwrotność poprzez identyczność w G/K; relacja dla u daje drugie złożenie. Naturalność względem N→N'. |
| U40 | PASS | PASS | d_n z tensora, delta^n z prekompozycji; oba kwadraty zerowe, poprawne indeksy i ilorazy jąder przez obrazy. Dla n=0 obraz koróżniczki w stopniu -1 zerowy. |
| U41 | PASS | PASS | Tensor rozdziela dowolną sumę prostą i relacje o skończonym nośniku; naturalne transformacje z sumy prostej odpowiadają pełnemu iloczynowi grup, nie sumie prostej. Pusty zbiór indeksów daje grupę zerową po obu stronach. |
| U42 | PASS | PASS | Komórkowa homotopia względna końców, produkt z trywialnym I. Zorientowany pryzmat ma brzeg boków plus (-1)^n razy różnicę końców. K_n=(-1)^n F_* na pryzmacie; w dK+Kd boki mają przeciwne znaki, także n=0. Naturalność operatora na punktach stałych i addytywne funktory tensor/Nat dają homotopie kompleksów Bredona, nie tylko obiektowe izomorfizmy homologii. Przybliżenia komórkowe i Whitehead dają dobrze określone homomorfizmy i niezmienniczość. |
| U45 | PASS | PASS | Zbiór klas izomorfizmu skończonych H-zbiorów, grupa z relacjami addytywnymi; produkt kartezjański respektuje relacje w obu zmiennych i jednostkę. |
| U46 | PASS | PASS | Rozkład na orbity, klasyfikacja stabilizatorów przez sprzężenie; homomorfizmy liczności orbit i odwrotny na bazie klas, skończoność zbioru reprezentantów. |
| U47 | PASS | PASS | Homomorfizmy punktów stałych respektują sumę rozłączną i iloczyn. Niezerowy współczynnik wymaga zawierania sprzężenia, więc przy uporządkowaniu rosnącą licznością macierz jest górnotrójkątna; na przekątnej dodatni indeks normalizatora. Odwracalność nad Q daje iniekcję nad Z i izomorfizm Q-algebr. |
| U49 | PASS | PASS | Wspólne obiekty B_*, B^*, typy f_* i f^*, izomorfizmy, addytywność i aksjomat produktu włóknistego. Obie strony aksjomatu mają dziedzinę B(T), przeciwdziedzinę B(S). |
| U50 | PASS | PASS | Typy restrykcji i transferów oraz rzuty przechodnie; gamma_g(aK)=ag^{-1}(gKg^{-1}), niezależność reprezentanta i odwrotność. Złożenie c_g c_h daje c_{gh} z właściwą podgrupą pośrednią. |
| U51 | PASS | PASS | Orbity produktu włóknistego odpowiadają K\H/L, stabilizator J_h; drugi rzut to p_{I_h}^L po gamma_{h^{-1}}, więc restrykcja jest c_h r_{I_h}^L. Pierwszy rzut daje t_{J_h}^K. Sumowanie przez addytywność i aksjomat produktu włóknistego daje formułę, niezależną od reprezentantów. |

14/14 jednostek R3/S3 PASS, 6/6 dowodów. Łącznie druga stabilizacja 45/64 (70,3125%). U43/U44/U48/U52 pozostają w osobnej ścieżce przykładów 1+1, bez ponawiania rachunków.

Zależności: zgodność aktualnego drzewa z raportem pierwszej stabilizacji potwierdziła AA-03 11b4178f0c6a9959a97d7f23799c1a45c0f58a95, AT-05 42ddcff91f02a599ad1d6c18f847254cea8a827f, AT-06 e4e8fee73a5edffeaa50fbe308e8e6fb59e60416, AT-34 c40d47af6909530992eb90251f72a8f6949217b8 (dwa cele w przykładach). Zbiór siedmiu zewnętrznych celów i wszystkie źródła sekcji niezmienione; zachowano dowód ich wcześniejszej kontroli. W U42 wykorzystano rozpisany argument pryzmatu i wcześniej zweryfikowane względne przybliżenie komórkowe May I.3.4. Pełny odczyt May I.4 i globalny skan archiwów nadal otwarte; nie deklaruje się nowej weryfikacji tych źródeł.

Kontrola statyczna: 7 sekcji, 64 unikalne etykiety, brak nierozwiązanych lokalnych ref/eqref, zrównoważone środowiska. Bez checkoutu, wykonawczego P2, CI/PDF, aktywacji i formalnych awansów. Następnie druga stabilizacja sekcji 7.
