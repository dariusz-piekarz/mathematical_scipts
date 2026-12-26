# AZ1-18 — pierwsza stabilizacja: rewalidacja sekcji 4, odczyt sekcji 5–6

10.12.2026. Wejście e74cfdfecf70a12ab4948a795ab4c10cdfa28014, gałąź az1-integration-2026-12-08. AGENTS.md 618c1b2f9e100ef6d42383c81d6e18c3a866d656 oraz dokumenty §1, DK-01, pilotaż, plan i rejestry ponownie pobrano. Szkic 09b71ca28d340e642bae0d12be835b8b5eb97652 zgodny z raportem part-02. Odczyt ręczny i kontrola tekstowa, nie niezależna recenzja.

## Rewalidacja sekcji 4

| Jednostka | R3 | S3 | DG-01 i wynik |
|---|---|---|---|
| az1:def:principal-value | PASS: k=0, ciągłość na pełnym przedziale, brak granicy wewnętrznej, k>0 i niezależne granice | PASS: jawnie I() i jego wartość, przedziały i typ promieni | zgodność z definicją dla k>0 i na całej prostej; 1/2 |
| az1:thm:principal-value-residues | PASS: przy k=0 pierwotny cykl, brak małych łuków, I() jest całką właściwą; przy k>0 wcześniejsze argumenty zachowane | PASS: zastosowanie definicji I() na [-R,R] | zgodność wzoru przy pustych T i S, orientacji, granic niezależnych i następnej granicy R; 1/2 |

Sekcje 1–4: 17/17 grup 1/2. Korekta arytmetyczna raportu part-02: sekcje 3–4 mają cztery, a nie trzy dowody (dwa w każdej sekcji). Na koniec part-02 było 7/8 czystych dowodów sekcji 1–4, po rewalidacji 8/8. Nie zmieniono odbiorów jednostek, tylko licznik.

## Sekcje 5–6

| Jednostka wejściowa | R3 | S3 | DG-01 / wynik |
|---|---|---|---|
| Kontekst gałęzi, w. 986–1019 | PASS po doprecyzowaniu dziedziny -z | luka kolejności: Log po użyciu; rozróżniono potęgę rzeczywistą i gałąź | definicja całki na dodatniej półprostej przeniesiona przed twierdzenie; 0/2 do ponownego odczytu |
| az1:thm:keyhole-power-integral, 1021–1222 | PASS po uzupełnieniu; r,R,delta i S, w tym pusty zbiór, poprawne, indeksy i znaki poprawne | doprecyzowano znak przed drugą całką, zakresy parametrów i stosowanie całki niewłaściwej | jawna zmiana zmiennej x=r0-t przed zastosowaniem prawostronnego kryterium AM1-32 do lewego końca; oszacowanie przy przejściu od zbieżności jednostajnej do całek; 0/2 |
| Uwaga 1224–1228 | PASS | PASS | dla całkowitego α brak niezerowego skoku, kontur nie przebiega po cięciu; 1/2 |
| az1:lem:cotangent-kernel, 1232–1299 | PASS: przedłużenie, proste bieguny, residua 1, wszystkie boki kwadratu | PASS | oszacowanie ilorazu wykładniczych na bokach pionowych i poziomych, dolne ograniczenie mianownika, znaki; 1/2 |
| az1:thm:cotangent-residue-sum, 1301–1427 | PASS po uzupełnieniu jednoznaczności przedłużenia na C, przypadek P=0, usuwalne osobliwości | PASS po nazwaniu i wskazaniu rzeczywistych ciągów do porównania | jawne zastosowanie AZ1-15::az1:thm:rational-extension-orders i zasady identyczności; AM1-09::ma1:thm:series-comparison, poprawiono nazwę szeregu odwrotności potęg; sprawdzono hipotezy kanonicznego lematu o indeksie kwadratu, skończoność sumy i zanik całki; 0/2 |

Sekcje 5–6: 2/5 grup i 1/3 dowodów z pierwszym czystym odczytem; trzy grupy wymagają ponownego odczytu. Narastająco 19/22 grup, 9/11 dowodów, 4/6 sekcji z pierwszym czystym odczytem. Pokrycie pierwszego odczytu całego źródła 100%, pełne rundy nadal 0/2. Nie zaliczono korekt jako czystych odczytów.

Wyjście 24a49df86818ed189ac9f72f1229495d4956f0ec, commit 7ca6521b5917884cd0a4017077e37a8e72ef0046. Osiem lokalnych zastąpień, 1456 wierszy, 14 etykiet, 11 dowodów, 18/18 lokalnych, 52/52 kwalifikowanych wystąpień (35 celów), poprawne zagnieżdżenie środowisk. Sekcje 1–4 identyczne tekstowo, etykiety zachowane. Liczba dowodów w sekcjach 1–6 odpowiednio 1,3,2,2,1,2. Zależności zgodne: AZ1-01 99a844b81bb8d224104e155350ca3988dcb67e85, AZ1-03 6a7235de1819226b60878f91af8cbda40b2aefe2, AZ1-05 6222a5802e34522ed653c221130382be4ec78243, AZ1-07 0d5943891f4f73a96bde6b81d0f84c0c32684ed4, AZ1-15 3069de24d94968db4b7f016c192c1badbea7f516, AZ1-16 d1a4fdb4883d3250f72366190751fe294fb2c04e, AM1-09 448446410d5cd31bcf3dd46ed52cbad84ad88065, AM1-32 9f736dcafa5a11cc522c837b39c9fea4cb286eff. Kontrola odsyłaczy tekstowa, nie produkcyjny resolver. Bez nowych przykładów, aktywacji, CI/PDF szkicu, formalnych awansów i zmian ITER6. Archiwa i centralne rejestry otwarte.

Następnie: rewalidacja trzech zmienionych grup sekcji 5–6; po czystym odczycie domknięcie pierwszej rundy i druga stabilizacja sekcji 1–2.
