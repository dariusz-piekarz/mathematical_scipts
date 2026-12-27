# Etap 68 — TD4-12: złożenie nieaktywnego kandydata z GW-31/32 (27.12.2026)

- Przypięte wejście ITER6: `9bd01530b0e6f3cad9d2e55b73c9903310adf52f`. Właściciel: kontynuacja DG/TD.
- GW-31: `70e61310256173a2798f7001f8e128b27c5a27ce` — 21 etykiet, 4 TikZ; aktualne DG-01 pending, E0, J stale. GW-32: `769a23fc031062edb750a6f6e24641d415c6ce11` — 18 etykiet, 2 TikZ; aktualny historyczny DG-01/E3 na tym samym blobie.
- Kandydat: [TD4-12](TD4-12-kandydat-konstrukcja-parka.tex), blob `17846ef3bb2ab5b0674809643e3c6b9818548878`, 1825 wierszy. Źródła aktywne niezmienione.

## Delta konstrukcji

1. Jeden rozdział: konstrukcja Parka, typ homeomorfizmu i egzotyczna struktura gładka. GW-31 zachowuje sześć sekcji, GW-32 staje się siódmą sekcją z sześcioma podsekcjami. Zachowano obie historyczne etykiety rozdziałów (druga jest teraz kotwicą sekcji).
2. Zachowano kolejność wszystkich 39 etykiet oraz wszystkie sześć bloków TikZ dokładnie znak w znak. Nie przenoszono ogólnej teorii z TD4-17/DG4; fragmenty o E(1), komorach i Taubesie w TD4-12 służą konkretnej konstrukcji Parka, a ich przyszłe rozgraniczenie z właścicielami ogólnych twierdzeń pozostaje elementem audytu delty.
3. Zmieniono odsyłacze do zewnętrznych jednostek na kwalifikowane identyfikatory właścicieli, poprawiono sformułowania o poprzednim/następnym rozdziale, usunięto przestarzałe komentarze montażowe. Zamknięcie wskazuje konkretnie TD4-10, nie obiecuje następnego rozdziału. Uzgodniono listę danych zewnętrznych: prosta spójność dopełnienia wynika z argumentu GW-31, nie jest przyjmowana jako niezależne twierdzenie zewnętrzne. Nie zmieniano rachunków ani rysunków.
4. Zachowano dowodową niezależność konstrukcji TD4-17 od Parka; odsyłacze TD4-12 do grafów dualnych i rozdmuchania węzła prowadzą do wcześniejszych kontraktów w kandydacie TD4-17, a nie do jego zastosowania do Parka.

## Kontrola źródłowa

- 39/39 etykiet w pierwotnej kolejności, bez duplikatów.
- 6/6 bloków TikZ identycznych.
- 31/31 lokalnych wystąpień odsyłaczy rozwiązuje się w kandydacie.
- 20/20 kwalifikowanych wystąpień, 16 różnych celów, po jednej etykiecie w przypiętym źródle.
- Zbilansowane środowiska; jedna komenda chapter, 7 section, 6 subsection.

| Cel kwalifikowany | Blob źródłowy | Rodzaj |
|---|---|---|
| `TD4-17::sec:gw65-dual-graphs` | `b797b54508854d00dcf1bba552c8ebacca8103f3` | inactive_candidate |
| `TD4-17::prop:gw65-node-blowup` | `b797b54508854d00dcf1bba552c8ebacca8103f3` | inactive_candidate |
| `TD4-09::prop:tg-rb-linkingform` | `a7183f14aaf435700d835aa52e72806ca9bb0ac8` | inactive_candidate |
| `TWZ-01::ch:teoria-wezlow` | `2a4939b59f684ddbd6b18f90050e39ed9a4ee4e5` | active |
| `TD4-09::thm:tg-rb-casson-harer` | `a7183f14aaf435700d835aa52e72806ca9bb0ac8` | inactive_candidate |
| `TD4-09::st:tg-rb-boundary-kernel` | `a7183f14aaf435700d835aa52e72806ca9bb0ac8` | inactive_candidate |
| `TD4-09::ch:tg-rational-blowdown` | `a7183f14aaf435700d835aa52e72806ca9bb0ac8` | inactive_candidate |
| `DG4-01::sec:tg-sw-selfdual` | `b3526526cf642ec40a86e81898cfd0966fd1a12b` | planned_owner_in_residual_GW-28 |
| `DG4-14::prop:tg-sw-general-index-pairing` | `b3526526cf642ec40a86e81898cfd0966fd1a12b` | planned_owner_in_residual_GW-28 |
| `DG4-11::prop:gw29-small-chamber` | `31534468274cc60be2f0c715ff39b1aabeb3dd4f` | planned_owner_in_residual_GW-29 |
| `DG4-11::prop:tg-sw-wall` | `31534468274cc60be2f0c715ff39b1aabeb3dd4f` | planned_owner_in_residual_GW-29 |
| `DG4-10::thm:tg-sw12-regular` | `cf99ede6069f6c6278a2dbe05e86bcbbd0b77fdc` | planned_owner_in_residual_GW-30 |
| `DG4-11::prop:tg-sw12-count` | `cf99ede6069f6c6278a2dbe05e86bcbbd0b77fdc` | planned_owner_in_residual_GW-30 |
| `DG4-11::prop:tg-sw-cobordism` | `31534468274cc60be2f0c715ff39b1aabeb3dd4f` | planned_owner_in_residual_GW-29 |
| `DG4-09::thm:tg-sw12-spinor-bound` | `cf99ede6069f6c6278a2dbe05e86bcbbd0b77fdc` | planned_owner_in_residual_GW-30 |
| `TD4-10::ch:tg-knot-surgery` | `0e1f04245adae361606ef9a4cb028b642ec8a955` | inactive_candidate |

**Granica wyniku:** kwalifikowane odsyłacze do DG4 są propozycją właściciela z mapy etapów 66–67 (dla sekcji mieszanych przypisanie konkretnego kontraktu: formy samodualne DG4-01, parowanie DG4-14, kobordyzm DG4-11). Sprawdzono rzeczywiste etykiety w GW-28/29/30, nie przyszły resolver. Przypisania i ewentualne deduplikacje dopiero w złożeniu tamtych tomów. Nie aktualizowano kanonicznych rejestrów statusów, aktywnych źródeł, routingu ani aliasów. Nie wykonano formalnego audytu matematycznego, CI lub kompilacji.

## Punkt wznowienia

6/16 residualnych GW przygotowanych (107/254 historycznych etykiet, 14/27 TikZ), poza produkcją. Następnie jeden naprawczy odczyt delty TD4-12: GW-31 wymaga domknięcia brakującego pokrycia aktualnego bloba; GW-32 zachowuje dowody starszego zakresu, rewalidacja jedynie fragmentów dotkniętych zmianą kontraktu scalenia i zależności. Następnie wspólny E3/DG-01, S3/R3 z DK-01 i odbiór techniczny przed aktywacją zgodnie z AGENTS. Nie ponawiać odebranych zakresów bez zmiany wejść.
