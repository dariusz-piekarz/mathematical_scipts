# P0 DG4/TD4 — preflight po podziale GW (26.12.2026)

Przypięte źródła: `aa75ffa94c0a2f2145829360fdf4bf7cc8aa6353`. Odbiór nowych tomów GW zapisany na `a05ccadffddc33146f41ef174b05a14661c8d58e` (zmiany między tymi commitami: dwa raporty oraz cztery rejestry, bez zmian sprawdzanych źródeł). Właściciel: kontynuacja DG/TD. Zakres: wyłącznie rozpoznanie aktywacji i zmian zależności, bez zmieniania matematyki, bez powtarzania odebranych audytów. Zachowano wszystkie historyczne dowody.

## 1. Stan P0

| Rozdział | Blob szkicu | Zależności przypięte | Zmienione | Odsyłacze kwalifikowane źródłowo |
|---|---|---:|---:|---:|
| TD4-15 | zgodny | 6 | 1 | 9/9 |
| TD4-16 | zgodny | 19 | 4 | 20/20 |
| TD4-17 | zgodny | 24 | 7 | 34/34 |
| TD4-18 | zgodny | 25 | 9 | 18/18 |
| TD4-19 | zgodny | 13 | 3 | 19/19 |
| DG4-13 | zgodny | 11 | 5 | 24/24 |
| DG4-15 | zgodny | 8 | 2 | 30/30 |

Wynik: 7/7 niezmienionych szkiców, 31/106 zmienionych par rozdział–zależność (15 różnych plików). 154/154 wystąpienia, 97 różnych kwalifikowanych celów istnieje we wskazanym aktywnym pliku lub w jednym z siedmiu szkiców. To kontrola źródłowa po identyfikatorze i etykiecie, nie produkcyjny resolver. Brak aktywacji DG4/TD4 w katalogu. Zmienione zależności nie resetują automatycznie lokalnych E3/DG-01/S3/R3; nie przypisujemy im jednak wcześniejszego odbioru technicznego bez rozliczenia wpływu.

W 25 parach rozdział–bezpośredni cel w zmienionych przypiętych plikach porównano wycinki tekstu wokół etykiet: 11 identycznych, 14 z deltą, 0 utraconych. W szczególności:
- GW-22: twierdzenie o brzegu uchwytów pozostaje, odesłanie o chirurgii Dehna przeniesiono do TWZ-13.
- GW-25: twierdzenie o usuwaniu składowej ±1 pozostaje, lemat Schura w TGRF-16.
- GW-26: wzory niezmienników pozostają, lemat o wyznacznikach w TGRF-16.
- GW-28–30: doprecyzowania konwencji całek, spinorów, przykładu ściany i drogi w przestrzeni danych; trzeba zachować zgodność kontekstu zastosowań.
- GW-32: zapis parowania perturbacji samodualnej z formą harmoniczną zmieniono na parowanie L²; dla samodualnych form używanych w DG4-13 zachodzi ∫η∧ω = ⟨η,ω⟩_{L²}, więc sama zamiana zapisu nie zmienia funkcji ściany. Nie przenosimy tego argumentu na dowolną niedomkniętą formę jako klasę kohomologii. GW-29/32 zachowują znak ściany w analizowanych sformułowaniach.
- ALG-06: dopisano przykład powierzchni kubicznej Cayleya, bez usuniętych linii w porównaniu wielozbioru wierszy i bez utraty etykiet; nie powtarzać audytu adjunkcji z tego powodu.

Są to wycinki i kontrola różnic, nie pełne rozliczenie niejawnych zastosowań (np. nowsza konstrukcja Parka w GW-31 i jej zależności od GW-65). Szczegóły pinów w `expansion.json`, pole `activation_preflight_2026_12_26`; historyczne piny nie zostały zastąpione.

## 2. Nowi kanoniczni właściciele

W 15 zmienionych plikach znaleziono 75 usuniętych etykiet. Wszystkie 75 znaleziono dokładnie raz w sprawdzonych docelowych aktywnych rozdziałach:

| Cele | Liczba |
|---|---:|
| `chapters/pl/topological_graph_theory/16-grafy-wazone-plumbing-i-operacje.tex` | 40 |
| `chapters/pl/knot_theory/19-konkordancja-i-rodzaj-czterowymiarowy.tex` | 15 |
| `chapters/pl/topological_graph_theory/13-grafy-rozkladow-jsj-i-rozmaitosci-grafowe.tex` | 7 |
| `chapters/pl/knot_theory/13-uzupelnienia-wezlow-i-chirurgia-dehna.tex` | 11 |
| `chapters/pl/knot_theory/14-geometria-hiperboliczna-uzupelnien.tex` | 2 |

23/23 odsyłacze kwalifikowane z tych zmienionych plików do TGRF/TWZ wskazują istniejące etykiety źródłowe. Żaden bezpośredni odsyłacz w siedmiu P0 nie wskazuje etykiety usuniętej z dawnego rozdziału. Nie zmieniano ich mechanicznie.

Odbiór nowych tomów udokumentowano w `audits/graph_and_knot_theory/2026-12-26-GW-odbior-produkcyjny.md`: TGRF 20 rozdziałów/216 stron, DGR 12/109, TWZ 20/189, GW residualny 16/146. Nie ponawiamy ich odbioru.

## 3. Granice materiału — decyzje robocze, bez nowych dopisków

| Zakres przyszłego DG/TD | Właściciel pomocniczy | Konsekwencja |
|---|---|---|
| TD4-02/04/09, DG4-17 | TGRF-16, TGRF-13 | Grafy plumbingowe, macierze, formy splecenia, ułamki łańcuchowe, C_p/C_{p,q}, grafy JSJ: odsyłać zamiast przepisywać; TD4 pozostawia geometrię wymiany i klasyfikację. |
| TD4-19, TG3-01 | TGRF-14/15 | Grafy przecięć i kody kolorowane zachować w TGRF; TD4 zachowuje trisekcję jako rozkład gładki, twierdzenie stabilizacyjne, domknięte diagramy Kirby'ego. Grafy to nie pełne dane diagramów. |
| TD-06/07 | DGR-08/09/10 | Grafy Reeba, dyskretna teoria Morse'a i kompleksy Morse'a–Smale'a. TD zachowuje funkcje gładkie, przepływy i uchwyty. |
| DG-09/12/14/15 | DGR-01–06 | Przy potrzebie odsyłacz do dyskretnych krzywizn, Gaussa–Bonneta, Laplace'a/Hodge'a/form; nie zastępować twierdzeń gładkich ich dyskretnymi odpowiednikami. |
| TD4-13/21, TG3-03 | TWZ-13/14/19 | Węzły, chirurgia Dehna, geometria uzupełnień i konkordancja pozostają w TWZ; TD4 zachowuje operacje 4D. |
| TD4-17 i GW-65 | Właściciel do uzgodnienia z koordynatorem | Nakładanie: model lokalny, skręty Dehna, homologia, faktoryzacja, uchwyty, χ, π1. Unikat TD4-17: E(n), transformacje logarytmiczne i Dolgachev. Unikat GW-65: ołówki/pęki, grafy włókien osobliwych, IV*, wymierna kontrakcja i zależności GW-31. Uzgodnić wspólnego właściciela jednostek i przenieść unikatowy materiał wraz z etykietami. Nie aktywować dwóch równoległych pełnych wykładów przed uzgodnieniem. |
| TG3/TD4, GSK | GW-66 | Otwarte księgi i chirurgia kontaktowo-symplektyczna pozostają aktywne do ustalenia docelowego właściciela; bez dopisywania ich kolejnego wykładu. |

## 4. Następny etap

1. Rozliczyć bezpośrednio semantyczną deltę GW-65/TD4-17 oraz nowe zależności GW-31; wykonać mapę jednostka → właściciel z zachowaniem etykiet w obie strony. Nie edytować aktywnych źródeł GW bez uzgodnienia z koordynatorem.
2. Przygotować atomowego kandydata DG4/TD4, uwzględniając residualne GW i odzyskane rozdziały, bez wycofywania obecnych książek przed odbiorem. Zachować robocze identyfikatory P0 do decyzji o numeracji; nie tworzyć pustych rozdziałów. Katalog, preambuły, mapowanie prefiksów aplikacji i routery nie obsługują jeszcze DG4/TD4; wzorować się na świeżym podziale GW, nie kopiować gotowych statusów.
3. Po rozliczeniu delty: scoped CI/PDF/resolver, kontrola aliasów, formalizacja rejestrów na przypiętym kandydacie. Bez ponawiania matematyki niezmienionych jednostek.

**Stan:** 7/7 lokalnych odbiorów historycznie wykonanych i bloby zgodne; kontrola źródłowa kwalifikowanych celów 154/154; produkcyjna aktywacja P0 oczekuje. Nie wygenerowano nowego PDF ani nie uruchomiono CI w tej partii.
