# AM1 — właściciele, archiwa i uzgodnienie czterech rejestrów po R3/S3 (11.12.2026)

Właściciel: AM1-DK01-R3S3-2026-12-09. Migawka `8e5f2bd6de27be2955a0e19588ac1b8487803d65`. Podstawa: [65 raportów i bloby](2026-12-11-AM1-R3-S3-reconciliation-01.md), [kontrola zależności](2026-12-11-AM1-R3-S3-dependency-reconciliation-02.md), AGENTS.md §5.1. Zachowano wszystkie historyczne dowody, bez ponawiania E3/DG-01. Nie nadawano nowego formalnego S, CI/PDF.

## Właściciele i celowany skan archiwów

- Katalog aktywny AM1 ma 37 rozdziałów, wszystkie bloby zgodne z raportem 01. Przejrzano osiem plików TeX w drafts/pl/mathematical_analysis_i; 70/70 wystąpień etykiet w siedmiu oznaczonych szkicach występuje w aktywnych właścicielach AM1-09/18/19/22/30/31/33/35. Osobny szkic rysunków nie ma etykiet; nie uznano samego braku etykiet za dowód równoważności całej zawartości.
- Sześć jednowymiarowych etykiet Bernsteina/Weierstrassa z migracji ma właściciela AM1-18, zero w aktywnym AM2-12. W szkicu AM2-12 po migracji 59/59 etykiet należy do aktywnego AM2-12. Historyczne manifesty migracyjne pozostawiono jako świadectwo wersji i nie przepisano ich blobów na późniejsze źródła.
- Przejrzano listę sources/pl i etykiety archiwalnego monolitu 'teoria całki.tex' (46); brak bezpośredniego dopasowania etykiet do ośmiu wymienionych właścicieli AM1. Nie stwierdzono potrzeby nowej migracji na podstawie tych danych. Nie jest to pełny skan wszystkich archiwów ani niezależna weryfikacja całej ich treści; pozostałe niejawne zależności i różnice nieoznaczonych fragmentów należy rozliczyć oddzielnie. Specjalizacje AM1–ME–RTPC zachowano zgodnie z raportem 02.

## Uzgodnienie rejestrów

Zastosowano wzorzec istniejący w AT: pending_consolidation_revalidation z poprzednim i bieżącym blobem, raportem napraw, lokalnym PASS oraz technicznym pending. W E3 i DG-01 nie zmieniono statusów historycznych, reviewed_blob ani clean_audit_evidence. Dowody odnoszą się do rzeczywistego dawnego odczytu. Nie tworzono fikcyjnych nowych 1+1/2+1. W global_library_inventory zachowano pole blob migawki, zapisano aktualne source_blob i punkt odbioru w 37 rekordach. W audit_registry zachowano M/E linked, historyczne CI/PDF/S przeniesiono do historii, aktywne CI/PDF/S oznaczono stale. Oznacza to 111 wpisów technicznych/spójności oczekujących, nie 111 nowych defektów. Aktualne identyfikatory zależności zapisano w mapach przejść przy każdym odpowiednim rekordzie; nie przypisano ich starym audytom.

| Rejestr | Sprawdzone wystąpienia | Nieaktualne historyczne | Zapisane przejścia (wystąpienia) |
|---|---:|---:|---:|
| catalog/global_detail_audit.json | 18 | 18 | 18 |
| catalog/example_detail_audit.json | 298 | 296 | 296 |
| catalog/audit_registry.json | 111 | 74 | 74 |
| Razem | 427 | 388 | 388 |

Wszystkie 427 wystąpień mają aktualny identyfikator odniesienia; 388 różni się od historycznego. Mapy deduplikują wielokrotne wystąpienia w obrębie rekordu z zachowaniem licznika. Nie utożsamiać zapisu przejścia z pełną rewalidacją niejawnych zastosowań. Zależności AA-11/19 były sprawdzone zakresowo w raporcie 02, LST-25/28 bez zmian; wszystkie kontrolowane bloby AM1 i zewnętrzne pozostają zgodne z odczytem raportu 02. Historyczny status E3/DG-01 37/37; lokalne naprawy 770/770 i 11/11 R3 według poprzednich raportów. Bieżący formalny S/CI/PDF 0/37.

| Rozdział | Aktualny blob | DG-01: przejścia | E3: przejścia | S: przejścia |
|---|---|---:|---:|---:|
| AM1-01 | `cadee2dd5ee3d886cc999ce23b333b2a421e338e` | 0 | 1 | 2 |
| AM1-02 | `93d34f694043d01406d5ee8e000071f12e16a830` | 0 | 1 | 2 |
| AM1-03 | `baf4a74bf74bdde7fdc62cae12ca714c57b42995` | 0 | 4 | 2 |
| AM1-04 | `83bc30b7d53c257e6fcc02ec166bffa6d3ba9947` | 0 | 3 | 2 |
| AM1-05 | `62e8f90f134b03e710dbe4d5eb04a4962cb855c5` | 0 | 3 | 2 |
| AM1-06 | `75ac24ce5853af095b9d074e0860915ea283077e` | 0 | 4 | 2 |
| AM1-07 | `9fe0ffef4840bb26fa5191a8fd6c976ec5a6d7b8` | 0 | 6 | 2 |
| AM1-08 | `23a5b47953927fdc0d7185b2221c529074dfbda8` | 0 | 7 | 2 |
| AM1-09 | `4b9c0d0e64d07e895df55dee35619bfa91183783` | 9 | 9 | 2 |
| AM1-10 | `274abafdb8a1b9adc2d3cc48217573855d82799d` | 0 | 9 | 2 |
| AM1-11 | `5c7500859528b2ac28e5d931a1053d0c01dc54db` | 0 | 10 | 2 |
| AM1-12 | `bc09630d7e82099188dff99e6bd5fc5b8a774754` | 0 | 10 | 2 |
| AM1-13 | `305a1565d09c11ea46ef5de2a6d6252f54ade966` | 0 | 11 | 2 |
| AM1-14 | `dac3e774841e2cbe40ebb0bc9ef90ac922bfba4b` | 0 | 11 | 2 |
| AM1-15 | `157d722f4814c0f2406340842e287a1b4643c05e` | 0 | 12 | 2 |
| AM1-16 | `849665a5fdb714cc1287f1995a7cf07d33c958f3` | 0 | 15 | 2 |
| AM1-17 | `175c8dec9253872a2618aebdac3224f957618f0a` | 0 | 15 | 2 |
| AM1-18 | `fb727712c1894027040752ae8fe8dcfe1d577796` | 0 | 51 | 2 |
| AM1-19 | `dde8ad26b80227af2527d142bc1c42bb00f629a4` | 9 | 114 | 2 |
| AM1-20 | `2839b704e2d8d2138ff56fd04b32c1c19b8597c7` | 0 | 0 | 2 |
| AM1-21 | `5a85d47fe928ff86b28419f1d9b9fd820e5c9f01` | 0 | 0 | 2 |
| AM1-22 | `7144941f847ae2510419857f52b5ae1d08f55477` | 0 | 0 | 2 |
| AM1-23 | `885a39e2f6698e1b258f9590b93ccdb2d410676c` | 0 | 0 | 2 |
| AM1-24 | `03c805050d997f7be0ed0976e51a13b12e5ef838` | 0 | 0 | 2 |
| AM1-25 | `261e4d39ca2955a675328569e5c256294df9b47a` | 0 | 0 | 2 |
| AM1-26 | `f4be2e21d3aecda1f3c0564a80a91ed0d1fa39fd` | 0 | 0 | 2 |
| AM1-27 | `b367745d62945be0ca2a38e233bf2e8b669eedc4` | 0 | 0 | 2 |
| AM1-28 | `369ca2c553a5622786a231b8d47f1ee8db753615` | 0 | 0 | 2 |
| AM1-29 | `c690b2584807b5334879c991ad420415ebd14230` | 0 | 0 | 2 |
| AM1-30 | `18657333469cfc952e6b459c653db0bad836dc40` | 0 | 0 | 2 |
| AM1-31 | `9e946c9833af35a6d5c54fc69e9cb5bed1254fe0` | 0 | 0 | 2 |
| AM1-32 | `21a26f2ab5f4bea21ed0d36fe13f83334b276af7` | 0 | 0 | 2 |
| AM1-33 | `b01244d270c65f54c02f283d2daf6a24690eb8c2` | 0 | 0 | 2 |
| AM1-34 | `fada01bbf8ea3754586b2cec4aba75475a55b28f` | 0 | 0 | 2 |
| AM1-35 | `bdfa05ffed9a575fb6916a3adce29cc438466e2f` | 0 | 0 | 2 |
| AM1-36 | `d05864848c4d212b856af5bd25075f0fb123787e` | 0 | 0 | 2 |
| AM1-37 | `2a1f2d1921b59279ccf3226661d0720c927433c9` | 0 | 0 | 2 |

## Ograniczenia i następny krok

Nie zmieniono źródeł, aliasów ani manifestów historycznych. Aktualizacja wyłącznie rekordów AM1 i planu; inne książki zachowane. Nie uruchomiono walidatorów JSON/rejestrów z checkoutu, selektora E3, produkcyjnego resolvera, CLI/listingów ani CI/PDF. Selektor E3 może nadal oznaczyć stare reviewed_blob jako stale; nie wolno w odpowiedzi ponawiać odebranych audytów, należy uwzględnić wyjątek §5.1 i rozliczyć bieżący odbiór techniczny oraz dotknięte zależności. Następnie kontrola techniczna wpisów i pełny resolver/graf jednostek, domknięcie pozostałych istotnych interfejsów, właściwe CI/PDF oraz finalny zapis formalny na zweryfikowanych wejściach.
