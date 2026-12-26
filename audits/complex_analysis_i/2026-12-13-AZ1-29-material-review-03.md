# AZ1-29 — sekcja 3, partia 1: końce pierwsze

13.12.2026. Przydział czatu AZ I i gałąź az1-29-boundary-2026-12-13 bez zmian. Źródło: drafts/pl/complex_analysis_i/29-zachowanie-na-brzegu.tex, commit 31e24101fc27c2bb556007f3663549ab5ebf15e2, blob a8204fa65146b2724d2bc19fe33fbf7c4f0c699a; wcześniejszy commit fc5c810839d9350cb03b1dd19132014af08712da. Poprzedni blob sekcji 1–2: 6a8241e73ac8dfc8b7816fd37015bafa26027951. Odczytano AGENTS.md i wymagane standardy, plan, katalog/inwentaryzację oraz rejestry na gałęzi; bez aktywacji.

## Zakres
Sekcja 3, od wiersza 728, 14 numerowanych jednostek i 8 dowodów, bez przykładów.
- definicja: az1:def:crosscut
- definicja: az1:def:null-chain
- lemat: az1:lem:prime-chain-escapes
- definicja: az1:def:prime-end
- lemat: az1:lem:prime-chain-equivalence
- definicja: az1:def:prime-end-impression
- lemat: az1:lem:prime-end-impression
- definicja: az1:def:prime-end-topology
- lemat: az1:lem:prime-end-neighborhoods
- twierdzenie: az1:thm:prime-end-impression-sequences
- lemat: az1:lem:prime-end-basepoint
- twierdzenie: az1:thm:caratheodory-prime-ends
- wniosek: az1:cor:prime-end-cluster-set
- wniosek: az1:cor:prime-ends-jordan

Zapisano dowody: opuszczania zwartych podzbiorów (drogi do punktu bazowego), równoważności, dobrego określenia i spójności zbioru granicznego, aksjomatów bazy i zbieżności, charakterystyki przez ciągi, niezależności od punktu bazowego, opisu wartości granicznych i przypadku Jordana. Średnica przekrojów nie jest utożsamiana ze średnicą odciętych obszarów. 

## Zależności i ograniczenia
W poprzednim kroku celowane przeszukanie 11 źródeł AZ1-22–28, TO-25/26 i materiałów zespolonych nie wykazało osobnej teorii końców pierwszych (trafienie Borel–Carathéodory dotyczy innego wyniku). Pełna kwerenda semantyczna i archiwalna nadal otwarta. Zewnętrzny kontrakt rozcinania przez przekrój oraz twierdzenie o końcach pierwszych: C. Pommerenke, *Boundary Behaviour of Conformal Maps*, Springer 1992, §2.4, tw. 2.15, DOI 10.1007/978-3-662-02770-7; potwierdzono bibliografię i numer twierdzenia w źródłach publicznych. Nie odtworzono jeszcze jego pełnego dowodu ani dowodu kontraktu rozcinania. Wnioski od niego zależne mają status warunkowy względem tego kontraktu. Lokalne twierdzenie dla obszarów Jordana wykorzystano bez ponawiania dowodu.

Kontrole statyczne: zgodność środowisk, unikatowość etykiet, istnienie lokalnych celów ref. Nie uruchomiono CI/PDF ani niezależnego audytu R3/S3. Żadna bramka formalna nie została awansowana. Następny krok: rozpisanie dowodu twierdzenia o końcach pierwszych i kontraktu rozcinania, rozliczenie zależności; następnie zbieżność jąder. Bez zmian ITER6, AZ1-01–28 i rejestrów aktywnego katalogu.
