# P3 — inwentaryzacja przydziałów, etap odczytowy (08.12.2026)

Migawka 9ac44b66594bdc81fed2517e4b06c15a57f3dfd6. Odczytano AGENTS.md, projekt koordynacji i 19 plików planów w docs/pl z nazwą zawierającą plan. To inwentaryzacja źródeł, nie lista wszystkich rzeczywistych sesji ani aktywny rejestr. Nie wolno tworzyć pustego rejestru, przypisywać właściciela na podstawie samej nazwy skryptu ani wnioskować o zwolnieniu przydziału z upływu czasu.

## Zakresy jawne w planach, bez potwierdzenia tożsamości sesji

| Zakres | Ścieżka w przypiętym drzewie | Blob | Ograniczenie |
|---|---|---|---|
| DA-14 | drafts/pl/differential_algebra/14-rownania-rozniczkowe-czastkowe-w-ujeciu-algebraicznym.tex | 91ce6f379ea10f60b679b69cd49bfe84805edc3e | przygotowanie; integracja odroczona |
| DA-15 | drafts/pl/differential_algebra/15-moduly-rozniczkowe-i-kategorie-tannakowskie.tex | 2df9fd2a597e40240faf92051d3a8028de8ed759 | stabilizacja 2/2; sceptyczny odbiór otwarty |
| AT-32 | sources/pl/algebraic_topology_candidate/32-wymierna-teoria-homotopii.tex | d3af05b8e25ae7e2b247713717daf9050738f673 | technika i integracja |
| AT-33 | sources/pl/algebraic_topology_candidate/33-zaawansowane-ciagi-spektralne-i-stabilne-grupy-homotopii.tex | e3135093e817233a02e8e3ff8bfc715537e2ebfd | przygotowanie, aktywacja po AT-32 |

Źródła: docs/pl/plan_rozszerzenia_algebry_rozniczkowej.md (666d2cb0a0d323e0518747ef1a1d6f57e4bb4017) wiersze 13–14; docs/pl/plan_rozszerzenia_topologii_algebraicznej.md (3ebfb0387a13c059ccea91d64a4feda93b042588), wiersze 14–15 i 95–97 oraz końcowy wpis. Wszystkie cztery ścieżki są różne, istnieją w drzewie, nie są aktywnymi rozdziałami katalogu. To nie cztery odrębne czaty; możliwe wspólne właścicielstwo w obrębie skryptu, wymagane uzgodnienie.

## Zakresy wynikające z bieżących zadań, wymagające jawnego potwierdzenia

- LIE-08: plan PLAN_ALGEBR_LIEGO.md (279c7bc7c2e948eb0612b6d7eb1234321b3845a9), ostatni wpis: pierwsza stabilizacja, blob c99722dfcdc570c0ab5cd510a81f5022ef14cf40. LIE-05–07 odbiory techniczne otwarte, przydział 04 zwolniony. P2 pakiet wejściowy dotyczył starszego bloba; aktualizacja wymagająca uzgodnienia z właścicielem.
- DA-13: aktywny rozdział, odbiór techniczny i formalny otwarty; nie łączyć automatycznie z przydziałami DA-14/15.
- ALG: plan 564fe9f814112c62183d744938bab7d3a4e51b28 wskazuje końcową rewalidację techniczną wszystkich trzech tomów. Starszy wpis przydziału szkicu ALG-24 nie dowodzi aktywnego przydziału: istnieje już rozdział aktywny oraz szkic. Wymaga określenia dokładnych ścieżek i sesji.
- AL: starsze przydziały AL-21–25 i rozszerzeń należy uzgodnić z późniejszym formalnym odbiorem 28/28. Nie rezerwować ich automatycznie.
- AA, AM1, AM2, DT, HA, OP, TO, NCL, MMT, LST/MOD, FA i pozostałe plany: nie ustalono aktualnego jawnego przydziału na podstawie odczytanych zapisów. Brak zapisu nie oznacza braku aktywnej pracy.
- Globalne prace nad CI, rejestrami, aplikacją i grafem: osobne uzgodnienie krótkotrwałych przydziałów plików wspólnych; nie rezerwować całego katalogu dla jednego czatu.

## Luka modelu P3

Obecny model rezerwuje aktywne rozdziały i nowe ścieżki chapters/pl oraz istniejące pliki dodatkowe. Szkic w drafts/pl lub sources/pl wymaga odrębnej klasyfikacji, aby nie obejść kontroli właściciela przez zwykły plik dodatkowy. Rozszerzyć schemat o istniejące i planowane szkice, kontrolę powiązania z książką, jawne przejście draft -> aktywny rozdział, osobny etap integracji i ochronę wspólnych planów. Nie inicjalizować rejestru do potwierdzenia właścicieli, zakresów oraz testu publikacji zdalnej. Nie zmieniano planów ani statusów.

## P1 i P2

CI 48097497058, job 147587493760: log końcowy potwierdza 35 canonical_reference_candidate dla LIE-07 i odtworzony checkpoint (brak upoważnienia do zapisu); wykonawczy odbiór P1 zakończony. Klasyfikacja semantyczna i ocena właścicielska odrębne. P2 LIE-08 rozpoczął właściciel według zwykłej procedury; brak dowodu, że zastosował nową mapę semantyczną. Nie zaliczać P2 na podstawie samej stabilizacji. Następny krok: rozszerzenie modelu o szkice i próba inicjalizacji na odrębnej gałęzi testowej; uzgodnienie P2 na aktualnym materiale.
