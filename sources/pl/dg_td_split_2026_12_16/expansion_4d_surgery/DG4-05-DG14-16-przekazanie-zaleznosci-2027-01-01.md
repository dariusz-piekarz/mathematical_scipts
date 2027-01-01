# Etap 106 — DG4-05, przekazanie zależności DG/TD (01.01.2027)

Zakres wyłączny: redakcyjna delta DG4-05 i mapa zależności dla strumienia DG4/TD4/TG3. Baza odczytu i przygotowania `65f6c078305cc4df33dd7c8ccd451d2ef168dab5`. Bez produkcyjnego routingu. Odczyt [planu podstawowego DG](../../../../docs/pl/plan_dg_geometria_rozniczkowa.md) (`cf7f120649607d1ac19cd70547ec388a5caed22c`) potwierdza, że DG-13–16 pozostają w kolejce odrębnego właściciela, aktualnie zajętego DG-05. Nie tworzymy równoległych kandydatów DG-14–16 ani nie zmieniamy jego planu. Odczyt 37 plików TeX z pakietów expansion_4d_surgery (34) i tg3_appendices (3); skan kwalifikowanych wystąpień DG-14/15/16, nie pełny resolver.

## Delta DG4-05

Blob `c3949c56361802e7757364830e205e5af8012bd4` → `18bee682e2337b0a4970dd981c15b013e1a7c8fe`. Trzy cele spinorowe przeniesiono z historycznego DG-04 do fizycznego LA-27, którego kanoniczny zakres potwierdza [pakiet DG03–04](../dg03_04/README.md); w docelowym DG-04 pozostają formy i rachunek Cartana. Aktualny LA-27: `a9707a48758aed713e8fb96018e9d0701cd6ee62`, istniejące etykiety, bez zmian jego pliku i statusów.

| Historyczny odsyłacz | Fizyczny cel LA-27 | Wiersz LA-27 |
|---|---|---:|
| `DG-04::ch:grass-spin` (w. 122) | `LA-27::ch:lin31-spinory` | 2 |
| `DG-04::prop:spin-chiral` (w. 147) | `LA-27::prop:lin31-spin-chiral` | 719 |
| `DG-04::ch:grass-spin` (w. 227) | `LA-27::prz:lin31-spin2` | 333 |

W ostatnim odsyłaczu jawnie wykazano z kwadratu iloczynu Clifforda wzór na wykładnik podniesionego obrotu. Skorygowano ogólny odsyłacz do R27 na dokładny przykład `prz:euler-p1-CW-26`, w tym jawnie przyjęte zewnętrzne twierdzenie Cherna–Weila dla wiązek zespolonych; R27 dowodzi transgresji dla rzeczywistych wiązek metrycznych, a identyfikację form Cherna z klasami topologicznymi dla kompleksyfikacji przyjmuje zewnętrznie. Nie rozszerzamy tej tezy na dowód, którego archiwum nie zawiera.

15/15 etykiet bez zmian (14 historycznych), 13/13 lokalnych, 1/1 TikZ identyczny, 9/9 kwalifikowanych źródłowo (5 fizycznych, 4 archiwalne). Klamry i środowiska poprawne. Na izolowanej kopii w chapters/pl: skanery matematyczny, terminologii i map bez naruszeń, oba self-testy PASS. Nie powtarzano sprawdzonych rachunków etapów 104/105. Bez formalnego odbioru.

## Rozliczenie 14 wystąpień w sprawdzonych pakietach

| Kandydat i wiersz | Etykieta docelowa na dziś | Źródło i wiersz | Docelowy skrypt/rozdział | Stan |
|---|---|---|---|---|
| DG4-05:53 | `DG-15::prop:hodge-symbol` | R28:284 | DG-15 | archiwalny |
| DG4-05:165 | `DG-14::prz:euler-p1-CW-26` | R27:191 | DG-14 | archiwalny |
| DG4-05:245 | `DG-14::ch:chern-weil` | R27:2 | DG-14 | archiwalny |
| DG4-05:527 | `DG-16::cor:dirac-dodatni-scalar` | R28:1861 | DG-16 | archiwalny |
| DG4-07:163 | `DG-14::thm:chern-weil-26` | R27:89 | DG-14 | archiwalny |
| DG4-08:226 | `DG-14::prop:euler-identification-26` | R27:497 | DG-14 | archiwalny |
| TD4-16-sumy-wzdluz-powierzchni-i-chirurgia-luttingera:51 | `DG-16::thm:otoczenie-tubularne` | DG16 (aktywne stare źródło):917 | TD-04 | fizyczny w starym DG |
| TD4-16-sumy-wzdluz-powierzchni-i-chirurgia-luttingera:67 | `DG-15::cor:transwersalnosc-wzgledna` | DG15 (aktywne stare źródło):904 | TD-02 | fizyczny w starym DG |
| TD4-16-sumy-wzdluz-powierzchni-i-chirurgia-luttingera:135 | `DG-15::thm:transwersalnosc-param` | DG15 (aktywne stare źródło):695 | TD-02 | fizyczny w starym DG |
| TD4-18-korki-akbuluta-skrecenia-glucka-i-wymiana-z-brzegiem:48 | `DG-16::thm:kolnierz-15` | DG16 (aktywne stare źródło):1353 | TD-04 | fizyczny w starym DG |
| TD4-19-trisekcje-diagramy-i-zamknieta-teoria-kirbyego:37 | `DG-16::thm:kolnierz-15` | DG16 (aktywne stare źródło):1353 | TD-04 | fizyczny w starym DG |
| TD4-19-trisekcje-diagramy-i-zamknieta-teoria-kirbyego:84 | `DG-16::def:obramowanie-normalne` | DG16 (aktywne stare źródło):1182 | TD-04 | fizyczny w starym DG |
| TG3-04:1173 | `DG-14::eq:gb-dalpha` | DG14 (aktywne stare źródło):4236 | DG-09 | fizyczny w starym DG |
| TG3-04:1195 | `DG-14::sec:gauss-bonnet` | DG14 (aktywne stare źródło):4086 | DG-09 | fizyczny w starym DG |

6/14 wystąpień to cele archiwalne bez fizycznego kandydata DG-14–16 (po delcie 6 różnych etykiet). 8/14 to fizyczne cele w dotychczasowym, jeszcze aktywnym DG, ale po podziale wymagające jawnego przełączenia do DG-09 (2), TD-02 (2) lub TD-04 (4); nie są obecnie błędami aktywnego resolvera. Zachować te etykiety w migracji, nie przestawiać odsyłacza na przypadkowy rozdział o tym samym numerze. Nie modyfikowano TG3-04/TD4-16/18/19, więc wcześniejsze dowody zachowano.

Przypięte źródła: R27 `e4685386ab2ad555ad4c175cb2ab6d864d59296d`, R28 `1e39f9c86340a5aa8259f8a8635ee278db8bf2cc`, DG14 `3273de577f24aadcc87866a52cd897c5c8ceb80f`, DG15 `cbcc2adeaaa46e817c2ece8f83e8146224d1e677`, DG16 `91f9761129cc03d5553ecd130059071df873f3a0`.

## Przekazanie do właściciela podstawowego DG

- DG-14: R27:1–1007; zachować dokładne kotwice `ch:chern-weil`, `thm:chern-weil-26`, `prz:euler-p1-CW-26`, `prop:euler-identification-26`. Nie zastępować formy Eulera wyłącznie topologiczną definicją; DG4-08 potrzebuje zgodności formy z klasą (R27:497). Ogólny Chern–Weil rzeczywisty i CGB pozostają w DG-14, dwuwymiarowy Gaussa–Bonneta z geometrii powierzchni w DG-09. AT zachowuje topologiczną klasę Eulera; zewnętrzny wynik zespolony jawny.
- DG-15: R28:1–678, kotwica `prop:hodge-symbol` (284) i bibliografia Hodge’a/Bochnera 2882–2888. Nie utożsamiać przyjętej alternatywy eliptycznej dla form na zamkniętej rozmaitości z problemem Dirichleta RRC. DG4-01 zachowuje 679–817.
- DG-16: R28:1646–1962, w tym `cor:dirac-dodatni-scalar` (1861), połączenie spinorowe, wzór Lichnerowicza, operator de Rhama i indeks Eulera. Geometrię spinową uzgodnić z pełniejszym LA-27. Dalszy ogólny wzór indeksowy R28:1963–2613 już fizycznie w DG4-05 zgodnie z etapem 105; por. `lem:hodge-local-index` i `eq:hodge-twisted-dirac-index`. Nie powielać tych dowodów, a we wprowadzeniu DG-16 wskazać ich właściciela. Odróżnić indeks ogólny od przypadku specjalistycznego ASD.
- R28:818–1645 pozostaje depozytem zastosowań relatywistycznych DG-19; R28:2614–2864 i bibliografia ASD 2874–2880 w DG4-08. Wspólna bibliografia indeksowa 2866–2873 pozostaje w DG4-05 i jako już istniejące źródło w DG4-08. Są to cytowania, nie dublowanie dowodów. Puste wiersze archiwum zachowane.
- Mapa etapu 8 (historyczna) ma wcześniejsze przypisanie R28:1963–2613; informacja powyżej jest nowszym rozliczeniem na podstawie etapów 104–105. Nie przepisujemy historycznego rejestru ani mapy etapu 98; w kanonicznym routingu użyć obecnego przydziału przy atomowym odbiorze.

Otwarte: fizyczne cele DG-14–16 po przygotowaniu przez właściciela, atomowa migracja ośmiu starych odsyłaczy, pełny zakres audytów i CI/PDF. Nie blokują pracy nad innymi kandydatami.

**Następnie:** Etap 107 — TG3-04: audyt naprawczy aktualnego kandydata GW-24/R30b, bez powtarzania odebranego TG3-03; potem DG4-05/07/08 i dalsze nieodebrane delty.
