# RTPC-28 — parametr Banacha pod całką Bochnera: odbiór delty

Data: 2026-12-17. Skrócona procedura globalna z AGENTS.md; kontynuacja raportu globalnego S, etap 09, oraz RTPC-17 z 17.12. Zapis bezpośrednio ITER6 zgodnie z decyzją użytkownika, bez dodatkowego PR.

## Zakres i manifest

Źródło: `chapters/pl/extended_differentiation_integration/28-rozniczkowanie-calek-wektorowych.tex`.
Poprzedni blob `3d30a3f4e98962fb85c78245c078327b4952cc22`, aktualny blob `0cf4c9ebc61415d5a1f3188176ac41c0e212da02`, commit treści `0760fd0b904ad874d711cee4b5a0e71d99678969`.
Dotychczasowe świadectwa: `2026-12-15-RTPC-28-formal-acceptance.md`, 5/5 sekcji, 36/36 R3/S3, 31/31 teorii i 27/27 dowodów, 5/5 przykładów, 49553537146 i 49553537131 PASS na starym blobie. Nie ponawiano żadnego z tych odbiorów.

Dodano jedną podsekcję `rtpc:subsec:bochner-banach-parameter` w sekcji 4, po dotychczasowych twierdzeniach o parametrze rzeczywistym i przed sekcją Sobolewa. Dwa nowe twierdzenia z dwoma dowodami, tekst ciągły wprowadzający i końcowy, brak nowych przykładów. Usunięcie wstawki odtwarza poprzednie źródło dokładnie. Nie zmieniano makr, etykiet historycznych, materiału AM2 ani pozostałych skryptów.

Odczytano aktualny zakres właścicieli, wcześniejsze rozpoznanie AM2/RTPC z 13.12 (aktualizacja 15.12) i etap 09. AM2-32 ma skończenie wymiarowe parametry skalarnej całki, RTPC-28 wcześniej krzywe z parametrem rzeczywistym, także wyższe rzędy. Kwerenda materiału przeniesionego AF-15B i historycznych odczytów potwierdza ten zakres; nie powielono twierdzeń o pochodnych krzywych. Nowy zakres to pełna różniczkowalność Frécheta funkcji parametru z E oraz wyższe pochodne w normach wieloliniowych.

| Właściciel | Blob wejścia |
|---|---|
| RTPC-17 | `e78c43fb1c46aacd57ba375ad313c6cede70b12d` |
| RTPC-18 | `f5d619226eaf83139d5eae9de725d6500c5d79a3` |
| RTPC-22 | `5ce6320cc7a77d961ce59fbb95db85068c971e4a` |
| AM2-32 (porównanie zakresu, nie nowy cel odsyłacza) | `c0920251dda43c7e5eab1a01a9dbfe200ed2c1b7` |

Wykorzystano 13 różnych celów ref (18 wystąpień) w RTPC-17/18/22/28, odczytanych w rzeczywistych źródłach: definicje Frécheta, klasy C^m i norm wieloliniowych, implikacja do pochodnych kierunkowych, izometryczne utożsamienie i oszacowanie wieloliniowe, nierówność o wartości średniej, silna mierzalność/granica/norma, Bochner względem dowolnej miary, wcześniejsze wyniki parametryczne. Nie dodano atlasref ani nowych powiązań między skryptami.

## 1. Przygotowanie i jeden audyt naprawczy

- Wybrano rzeczywiste przestrzenie Banacha E,X i zupełną miarę dodatnią bez założenia skończoności; wykorzystano wersję całki z RTPC-22.
- Oddzielono całkę wartości operatora na kierunku od całki operatorowej: nie założono mierzalności samego pola operatorów ani jego normy.
- W kryterium punktowym doprecyzowano wspólny zbiór zerowy dla pochodnej, definicję B=0 na nim, możliwe różne zbiory wyjątkowe dla oszacowań reszty, oraz osobno majorantę normy operatora B. Własność a.e. normy operatorowej oznacza nierówność poza mierzalnym zbiorem zerowym, nie wymaga mierzalności tej normy. R_h jest mierzalne dzięki ewaluacji.
- Przy C^m doprecyzowano lokalną otwartą kulę, wspólny zbiór wyjątkowy dla wszystkich parametrów i rzędów, izometryczne utożsamienie (pierwszy argument to nowy kierunek) oraz przypadek j=0 i E={0}. Zamiast nieuprawnionego całkowania supremum po nieprzeliczalnej kuli wybieramy kierunki świadczące o braku granicy w normie. Nie wymagamy ośrodkowości E ani X.
- Doprecyzowano wypukłość kuli i stosowalność nierówności o wartości średniej, ciągłość samej Phi oraz indukcję po rzędzie po złożeniu z I_A.

## 2. Jeden wspólny E3/DG-01

**DG-01 — PASS merytoryczny dla delty (2/2 twierdzenia, 2/2 dowody oraz tekst ciągły).** 
1. `rtpc:thm:bochner-banach-parameter`: dla ustalonego h silna mierzalność B(s)h wynika z granic ilorazów różnicowych na wspólnym dopełnieniu zbioru zerowego, przy zupełnej mierze. Ograniczoność operatora T do L^1 wynika z majoranty normy B. R_h jest normą silnie mierzalnej różnicy i ma mianownik dodatni; po wyborze dowolnego ciągu przyrostów przeliczalna suma zbiorów wyjątkowych pozwala zastosować skalarną zbieżność zmajoryzowaną. Otrzymano o(||h||) w L^1, nie tylko dla ustalonego kierunku. I_A jest kontrakcją dla każdego A, zatem ta sama reszta kontroluje wszystkie zbiory. Osobno h=0 i E={0}.
2. `rtpc:thm:bochner-banach-higher`: indukcja silnej mierzalności ustalonych ewaluacji przez ilorazy różnicowe; ograniczenie przez g_j razy iloczyn norm, całkowalność oraz wieloliniowość w L^1. Dla j<m reszta C_{j,h} w normie wieloliniowej punktowo dąży do zera po normalizacji; odcinek zawarty w kuli, C^1 i z majoryzowanej normy pochodnej dostajemy 2g_{j+1}. Gdyby norma reszty w L^1-valued operatorach nie dążyła do zera, wybieramy dla poszczególnych n stosowne jednostkowe kierunki. Każda wybrana ewaluacja jest mierzalna, ma granicę zero i całkowalną majorantę niezależną od n, co daje sprzeczność. Dla j=0 bez dodatkowych kierunków. Analogiczne świadectwa dla ciągłości T_j w normach wieloliniowych obejmują ostatni rząd m. Izometryczne utożsamienie zachowuje kolejność argumentów; kontrakcja I_A przenosi różniczkowalność i ciągłość każdego rzędu.
3. Tekst ciągły: typy Phi, F_A, I_A oraz klasy równości p.w. określone przed twierdzeniami; różnica pomiędzy mierzalnością operatorową i mierzalnością ewaluacji; nie twierdzimy, że kula Banacha jest zwarta. Skalarne wyniki pozostają odrębne.

**E3 — brak nowych lub zmienionych przykładów, kontrprzykładów i zastosowań pełniących ich funkcję.** Odczyt delty nie wykazał jednostki przykładowej wymagającej nowego rachunku; wszystkie pięć dotychczasowych przykładów w niezmienionym źródle zachowuje historyczne świadectwa. Nie nadano osobnego nowego formalnego E3.

## 3. Jeden wspólny S3/R3 (DK-01)

| Jednostka | R3 | S3 | Rozliczenie |
|---|---|---|---|
| Kontekst i definicje w tekście podsekcji | PASS | PASS | Zupełna miara dodatnia, rzeczywiste przestrzenie Banacha, otwarte U, przekroje, L^1-klasy i I_A; nie zakłada się skończoności miary. |
| `rtpc:thm:bochner-banach-parameter` | PASS | PASS | Wspólny N dla punktowej pochodnej, B na całym S, majoranty a,g i ich całki; dziedzina przyrostów i wyjątki dla każdego h; T jest ograniczonym liniowym operatorem do L^1; typ i jednostajny kwantyfikator A∈Σ; przypadek E=0 i zerowy kierunek. |
| Tekst o ewaluacji i całce operatorowej | PASS | PASS | Nie wnioskujemy istnienia całki w L(E,X) z istnienia całek w X; jawnie odróżniono typy. |
| `rtpc:thm:bochner-banach-higher` | PASS | PASS | m≥1, B_j(s,v), D^jf_s i normy wieloliniowe; lokalna kula i majoranty dla 1≤j≤m, jeden zbiór na kulę; wszystkie kierunki kwantyfikowane, j=0 i E=0, ewaluacja w ustalonej kolejności; normowe C^m, nie tylko ciągłość punktowa. |
| Uwaga końcowa w tekście | PASS | PASS | Lokalna dominacja na całej kuli, nie kompaktowość kuli w nieskończonym wymiarze; nie utożsamiono kontroli pojedynczych odcinków z kontrolą wspólną. |

## 4. Technika i formalizacja

Kontrole zakresowe: 3 nowe etykiety (1 podsekcja, 2 twierdzenia), 46 etykiet w całym RTPC-28, brak duplikatów względem źródła i odczytanych właścicieli, 18 odsyłaczy lokalnych (13 różnych celów) w delcie znalezionych w rzeczywistych aktualnych źródłach, poprawne zagnieżdżenie nowych środowisk i parzystość ograniczników matematyki śródtekstowej w akapitach. Przegląd istniejących kontraktów testów AF-15B i ME-30 nie wykazał stałego oczekiwania liczby środowisk RTPC-28. Nie uruchomiono dodatkowego ręcznego globalnego CI/resolvera ani kompilacji odrębnego PDF. Produkcyjny CI/PDF i resolver pozostają do jednego wspólnego odbioru po zaplanowanych deltach; nie przypisano wcześniejszych przebiegów do nowego bloba. Formalne rejestry zachowują świadectwa poprzedniego źródła; bieżący odbiór techniczny i formalny E3/DG-01 pozostaje OPEN do uzgodnienia z nowymi wejściami. Globalny S pozostaje OPEN.

Wcześniejsza korekta regresji RTPC-17 w historycznym workflow AF-14 ma potwierdzony PASS po zmianie testu (50063757719). Nie powtarzano odbioru RTPC-17; powiązany workflow RTPC/FSG 50063757827 pozostawał w toku przy sprawdzaniu.

**RTPC-18 — następnie:** brakujące uzasadnione elementy operatorów superpozycji/funkcjonałów całkowych i globalnej odwracalności (własność właścicielska FSG/AF/AM2 do potwierdzenia na aktualnych źródłach). Po ostatnim uzgodnionym rozszerzeniu wspólny zakresowy CI/PDF, resolver, cztery rejestry oraz domknięcie S bez ponawiania 29 rozdziałów.
