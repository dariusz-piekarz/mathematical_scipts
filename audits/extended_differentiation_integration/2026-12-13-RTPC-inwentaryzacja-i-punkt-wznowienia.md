# RTPC — inwentaryzacja i punkt wznowienia (13.12.2026)

Podstawa odczytu ITER6: `10c82776f57e10463496eebc3aa97a45ca9309fa`. Kontynuacja po zamknięciu AM1, zgodnie z końcowym wpisem w [planie AM1](../../docs/pl/plan_analizy_matematycznej_i.md) i AGENTS.md §§2, 4–7. Bez ponawiania odebranej matematyki AM1. Nie odnaleziono odrębnego planu lokalnego RTPC w drzewie pod nazwą RTPC/extended_differentiation_integration; niniejszy raport stanowi ograniczony punkt wznowienia, nie przejęcie innych przydziałów.

## Stan aktywnego zakresu

- 29/29 źródeł RTPC oraz entrypoint books/pl/extended_differentiation_integration.tex (blob 0acf646a9051826925d54eade9d6fead35e1a3ac) identyczne z drzewem 85c94c78b70774e29859435991a63fae9c1bda39. Run 48764025367 jest **AM1** PASS, nie samodzielnym odbiorem RTPC. Nie nadawać RTPC CI/PDF na tej podstawie.
- Inwentaryzacja: 20/29 blobów zgodnych; nieaktualne RTPC-02,03,04,06,08,10,16,21,28. Osiem z tych dziewięciu występuje jako zmienione w raportach kontroli migracyjnej z 04.12; zmianę RTPC-04 rozliczyć oddzielnie. Nie nadpisano rejestru wspólnego.
- DG-01: 24 pending, 5 in_progress (13,22,23,27,28); E: 29 E0. Kanoniczne M/E: po 29 linked; CI/PDF/S: po 29 unknown. Status in_progress sam w sobie nie jest dowodem aktywnego właściciela ani odbioru. Nie przejmować pięciu zakresów bez ustalenia ich historii i przydziałów.
- Cztery raporty 2026-12-04-spojnosc-01-08, 09-16, 17-23, 24-29: 29/29 rozdziałów kontroli kwalifikowanych odsyłaczy migracyjnych, 27 poprawek odwołań; bez zmian dowodów w tej kampanii. Zwykłe ref/eqref, zależności dowodowe, formalny odbiór M/E i techniczny pozostają otwarte. Wstęp książki deklaruje dwa audyty merytoryczne, ale nie zastępuje udokumentowanego pokrycia poszczególnych jednostek.
- Odrębne techniczne workflow: .github/workflows/rtpc-fsg-validation.yml; właściwy przebieg i artefakt PDF ustalić na zgodnych wejściach. Nie uruchomiono ponownego CI.

## Pierwszy zakres — RTPC-01, odczyt diagnostyczny

Źródło chapters/pl/extended_differentiation_integration/01-pochodne-uogolnione.tex, blob 85d5be6f93299a949cf7638591e333d567778f3d. Dwie sekcje, dziewięć formalnych jednostek (2 definicje, 1 stwierdzenie, 2 twierdzenia, 2 lematy, 2 przykłady). Odczytano źródło; nie jest to czysty odbiór ani dowód pełnego DK-01. Wstępne konkretne zgłoszenia S3:
- rtpc:def:dini: jawnie określić a,b jako liczby rzeczywiste oraz x jako dowolny punkt [a,b] w definicji pochodnych dwustronnych; wskazać rozszerzoną prostą jako przeciwdziedzinę.
- rtpc:prop:dini-relations: jawnie przywołać ciągłą funkcję H i przedział z definicji, wskazać x w (a,b).
- it:def:approx-derivative: określić x w R w definicji gęstości, znaczenie lambda_1 (jednowymiarowa miara Lebesgue’a) przed pierwszym użyciem, L w R oraz hipotezy przedziału. Odróżnić definicję od lokalności i wniosku o zwykłej pochodnej.
- it:lem:approx-derivative: określić skalary alfa,beta w R i jawnie zapisać wzór liniowości oraz warunek istnienia obu pochodnych; nie mieszać hipotezy jednoznaczności jednej funkcji z hipotezą liniowości dwóch.
- it:lem:approx-derivative-calculus: określić psi jako rzeczywistą funkcję na otwartym otoczeniu F(x), wskazać dziedzinę lokalnego złożenia i znaczenie Q_H w dowodzie.
- it:ex:approx-not-ordinary: określić dziedzinę psi oraz znaczenie C_c^1((-1,1)) albo jawny odsyłacz, a także dziedzinę definiowanej sumy F.
- rtpc:thm:approx-measurability: jawny odsyłacz do mierzalności całki względem parametru/Tonellego z hipotezami, typy B, m_n, v_n, zakres n i miary; w dowodzie rozróżnić funkcję i jej wartość w ustalonym x.

Nie klasyfikowano powyższych zgłoszeń jako wyczerpującej listy ani nie rozstrzygano jeszcze całego R3. Żadnej zmiany źródła, żadnego awansu statusu. W szczególności nie powtarzać rachunku przykładu po odzyskaniu ważnego dowodu jego odbioru.

## Następny krok

RTPC-01: odzyskać historyczne dowody M/E i zależności (w tym odsyłacz it:lem:perron-order, miara Lebesgue’a, Tonelli); ustalić przydział ograniczony do tego rozdziału w lokalnym punkcie wznowienia i wykonać celowany pełny odczyt R3/S3 z jednostkowym rejestrem, następnie wymagane naprawy. Jeżeli nie uda się odzyskać dowodu wcześniejszego odbioru E3/DG-01, nie stosować automatycznie wyjątku §5.1. Nie otwierać AM1 ani nie zmieniać innych skryptów bez rzeczywistego defektu. Pięć wcześniejszych in_progress i dziewięć rozbieżności inwentaryzacji rozliczyć na podstawie rzeczywistych raportów i blobów, bez fikcyjnego awansu.

## Przydział 13.12.2026 — RTPC-01

Właściciel: RTPC-DK01-01-2026-12-13. Zakres wyłącznie RTPC-01, blob wejściowy 85d5be6f93299a949cf7638591e333d567778f3d; naprawa kompletności i odbiór. Odczyt rejestrów: pending DG-01, E0, M/E linked; brak szczegółowego dowodu odbioru na tym blobie. Nie przejmować RTPC-13/22/23/27/28 ani zmieniać zależnych skryptów. Historyczne IT-00/01 z 25.11 dotyczą innych wyników (Riemann/Darboux), nie dowodzą odbioru RTPC-01. Następnie naprawa zakresu RTPC-01 i odrębna stabilizacja, chyba że odzyskano ważny wcześniejszy dowód.
