# Etap 66 — migracja pozostałego materiału dawnego GW do TD4/DG4/TG3

27.12.2026 • właściciel: kontynuacja DG/TD, zgodnie z poleceniem użytkownika. Migawka źródeł `4da1de09c6f1199b510e773a87a3429c4f9cef58`. Zapis na `467814ef6a425d2d90f7618a06ca8e53e49b3fef`; zmiany po migawce dotyczą AF/HA i rejestrów niezwiązanych z residualnym GW. Porównano wszystkie cztery wpisy książki residualnej w zmienionych rejestrach — identyczne. Pierwszą próbę zapisu przerwała zmiana HEAD; zachowano równoległe commity.

## 1. Stan rzeczywisty

Pięć nowych tomów GRF/AGRF/TGRF/DGR/TWZ obejmuje 87 rozdziałów i ma odbiór produkcyjny z 26 XII. W katalogu zachowano wyłącznie tymczasową pozostałość dawnego GW (16 jednostek), nie pełny tom GW. Zgodnie z aktualnym planem trójwymiarowy materiał kierujemy do TG3, a nie do nieistniejącego tomu TD3. Nie powtarzamy teorii grafowej, dyskretnej i węzłowej.

[Mapa przypiętych źródeł](./migracja-residualnego-GW-2026-12-27.json): 16/16 źródeł, 104 zakresy (nagłówki rozdziałowe i sekcje), 254/254 różnych etykiet, 27 środowisk TikZ, 34 kwalifikowane wystąpienia atlasref w dotychczasowych plikach. Propozycje właścicieli zakresów mieszanych wymagają rozdzielenia na kompletne jednostki i nie są aktywnymi aliasami.

| ID historyczne | Docelowe zakresy | Stan |
|---|---|---|
| GW-20 | TG3-03 | mapa robocza |
| GW-22 | TD4-03, TD4-02 | mapa robocza |
| GW-23 | TD4-04, TD4-04/06/07, TD4-04/17 | mapa robocza |
| GW-24 | TG3-04 | mapa robocza |
| GW-25 | TD4-03, TD4-03/TG3-03, TG3-03/TD4-03/19, TG3-08/TD4-03 | mapa robocza |
| GW-26 | TD4-09 | kandydat złożony |
| GW-27 | TD4-09 | kandydat złożony |
| GW-65 | TD4-17 | kandydat z odbiorem lokalnym, etap 65 |
| GW-66 | TG3-08/TD4-17, TG3-08, TG3-08/GSK, TD4-17/TG3-08, DG4-15/TD4-17/GSK, TD4-17/DG4-15/GSK | mapa robocza |
| GW-28 | DG4-09, DG4-01/TD4-02, DG4-04/09, DG4-09/11, DG4-13/12, DG4-14/TD4-09, DG4-11/TD4-14 | mapa robocza |
| GW-29 | DG4-10, DG4-09/10, DG4-10/11, DG4-11 | mapa robocza |
| GW-30 | DG4-09/10/11, DG4-09, DG4-10, DG4-11 | mapa robocza |
| GW-31 | TD4-12, TD4-11/17 | mapa robocza |
| GW-32 | TD4-12, DG4-11/TD4-12, DG4-12/TD4-12 | mapa robocza |
| GW-33 | TD4-10 | kandydat złożony |
| GW-34 | TD4-14 | mapa robocza |

W rejestrach źródłowych GW-28/29/30/32 mają verified/E3; 12 pozostałych ma pending/E0 z zachowanymi historycznymi dowodami. Odbiory techniczne produkcyjnego residualnego tomu są odrębnymi dowodami. Przed awansem nowego kandydata rozliczamy tylko brakujące pokrycie i rzeczywistą deltę, nie nadajemy statusu przez kopiowanie.

## 2. Złożenie pierwszej partii

- [TD4-09](TD4-09-kandydat-kontrakcja-wymierna.tex) — GW-26/27, blob `6191fb44c4596244720e0124b9cfd34b669627e1`. Jedno rozdziałowe miejsce na oba typy kontrakcji; część uogólniona zaczyna się sekcją z zachowaną etykietą dawnego rozdziału. Dwa wcześniejsze przejścia rozdziałowe uzgodniono z nową hierarchią; definicje konfiguracji i rachunki grafowe odsyłają do TGRF-16 zamiast kopiować dowody. Zachowano wszystkie treści źródłowe poza redakcją przejść, nagłówkami i dodanymi odsyłaczami.
- [TD4-10](TD4-10-kandydat-chirurgia-wezel.tex) — GW-33, blob `09f0770effd4fba26e89256d485e731b4d441fa7`. Zachowano pełen wykład Fintushela–Sterna, dowody, przykłady i ilustracje; zmiany: odsyłacze do TWZ-06/13, przyszłego DG4-09 i kandydata TD4-17, neutralne przejścia między tomami. Dwa dawne odwołania między rozdziałami zamieniono na kwalifikowane cele w przyszłych tomach.
- TD4-17 — zachowany wcześniejszy kandydat zespolony z GW-65, blob `b797b54508854d00dcf1bba552c8ebacca8103f3`; nie powtarzano jego odbioru.

| Kandydat | Historyczne etykiety | Lokalne wystąpienia | Kwalifikowane wystąpienia źródłowo | Oryginalny TikZ |
|---|---:|---:|---:|---:|
| TD4-09 | 24/24 | 19/19 | 12/12 | 2/2 |
| TD4-10 | 24/24 | 21/21 | 10/10 | 3/3 |
| Suma nowych | 48/48 | 40/40 | 22/22 | 5/5 |

Kontrola dokładnego tekstu środowisk TikZ: identyczne. Weryfikacja 22 odsyłaczy w przypiętych źródłach: 18 wystąpień do aktywnych TGRF/TWZ i 4 do nieaktywnych właścicieli (TD4-17, istniejący kandydat; DG4-09, etykieta thm:tg-sw-dimension w źródle GW-28). To nie jest produkcyjny resolver. Zmiana numeru dawnego rozdziału GW-27 na sekcję wymaga kontroli odsyłaczy przychodzących przed migracją.

## 3. Otwarte rozliczenia przed aktywacją

- TD4-09: archiwalny R36 (82–222) zawiera krótszy wariant kontrakcji i etykiety, które trzeba przypisać do TGRF-16 i TD4-09; zachowany bez zmian, nie usuwamy alternatywnego rysunku. GW-28: podnoszenie klas podstawowych należy rozliczyć w DG4-14/TD4-09 bez powielania formuł.
- TD4-10: R36 (266–koniec) zawiera m.in. alternatywne wyprowadzenie homologii zewnętrza przez Mayera–Vietorisa zamiast dualności Alexandera. Zachowano archiwum; nie uznano równoważności całych dowodów ani nie pominięto etykiet. Uzgodnić odsyłacze do TD4-15 (dane brzegowe) i przyszłego DG4-09 (wymiar oczekiwany).
- Wydzielić resztę materiału w porządku TD4-12, TD4-03/04, DG4-09–11 (zachować E3/DG-01 GW-28/29/30), TG3-03/04/08 oraz TD4-14; GW-66 podzielić według własności 3D i 4D oraz przyszłego GSK, nie tworząc nowego niezależnego kursu.
- Wykonać pojedynczy audyt naprawczy delty dwóch nowych kandydatów i rozliczyć brakujące pokrycie E3/DG-01/R3/S3 według AGENTS. Następnie technika, numeracja i atomowe aktywowanie wraz z katalogiem, rejestrami, historycznymi aliasami oraz CI i produkcyjnym resolverem.

**Stan:** 4/16 źródeł dawnego GW ma konkretnych kandydatów (licząc wcześniejszy GW-65); 68/254 historyczne etykiety zachowane w trzech kandydatach, 8/27 TikZ. 16/16 źródeł nadal aktywnych do odbioru migracji. Żadna aktywna ścieżka, rejestr ani formalny status nie został zmieniony. Brak nowej kompilacji i CI w tym etapie.
