# Audyty przyrostowe — kontrakt jednostek matematycznych (projekt v1)

Data: 08.12.2026. Podstawa: AGENTS.md §5, §6, §11; migawka `474770ad040283dc3fb62f7c9a1cbf3c829f47a7`. Projekt mechanizmu technicznego, nie nowa polityka akceptacji. Nie zmienia statusów, nie zastępuje źródeł M/E ani nie otwiera ponownie odebranych rozdziałów.

## 1. Rozdzielenie faktów

Cztery odrębne warstwy:
1. Inwentarz jednostek, generowany z przypiętego drzewa Git: wystąpienia, rodzaje, zakresy, etykiety, skróty, niepokryte fragmenty, diagnostyka parsera.
2. Tożsamość trwała: istniejąca kanoniczna etykieta lub trwały identyfikator przypisany po uzgodnieniu; aliasy historyczne i historia przeniesień. Numer sekcji, pozycja w pliku i hash nie są trwałą tożsamością. Nierozstrzygnięte dopasowanie pozostaje kandydatem.
3. Dowody odbioru: rozszerzenie kanonicznego modelu catalog/audit_registry.json i jego źródeł M/E; żadnego niezależnego rejestru PASS. Odrębne fazy i wymiary, wskazanie raportu, wersji jednostki, kontekstu i zależności. Wersja modelu przed wdrożeniem migracji wymaga uzgodnienia z istniejącymi konsumentami.
4. Kolejka rewalidacji: obliczana, bez mutacji dowodów; wskazuje powód, zakres, właściciela, wymagany etap, stan rozpoznania wpływu. Brak dowodów to unknown, nie automatyczny fail ani PASS.

## 2. Inwentarz i identyfikacja

Jednostki: definicje, twierdzenia, lematy, wnioski, dowody, przykłady, kontrprzykłady, uwagi z argumentacją, rachunki oraz istotny kontekst tekstowy i rysunki. Nie zakładać, że wszystkie mają środowisko lub etykietę. Wykrywać nieznane środowiska; nie pomijać nieprzypisanych fragmentów między blokami. Zagnieżdżone zakresy odwzorować bez podwójnego zaliczania audytów. Utrzymać surowe zakresy dla porównania.

Przykład z AA-01 (blob 8e88435871d142f1c49fdb1c663c13fb8cba3c76):
- aa:def:operacje i aa:def:grupa: istniejące etykiety definicji;
- aa:prz:monoidy: etykieta przykładu;
- aa:lem:jedynka-odwrotnosc: etykieta wyniku; następujący nieetykietowany proof jest osobną jednostką powiązaną z wynikiem, ale wymaga ustalenia właściciela; sam odstęp nie stanowi gwarancji tego powiązania;
- uwaga o łączności i definicja potęg całkowitych: jednostki bez etykiet;
- tekst przed pierwszą definicją ustala konwencję N, mocy i składania funkcji. Zmiana tego tekstu może wpływać na późniejsze jednostki mimo niezmienionych bloków.

Identyfikacja nowych jednostek bez etykiet: prototyp nadaje wyłącznie lokalny identyfikator wystąpienia (commit, ścieżka, zakres), nie trwałe ID. Dopasowanie po dokładnej treści, etykietach, właścicielu i kontekście to sugestia migracyjna; przypadki wielu identycznych wystąpień, rozdzielenia, scalenia i zmiany właściciela wymagają jawnego uzgodnienia. Nie dodawać masowo etykiet do TeX.

Minimalny rekord odczytu:
- occurrence_id, unit_id (nullable), kind, path, source_blob, range_bytes, labels, parent_occurrence, owner_result_id (nullable);
- content_sha256 (dokładne bajty), parser_version, context_refs, diagnostics;
- coverage_state = mapped / candidate / unresolved. Nie jest to status matematyczny.

Skrót jest wskaźnikiem zmiany, nie orzeczeniem równoważności. Początkowo brak normalizacji semantycznej; nawet usunięcie komentarza TeX może zmieniać znaczące odstępy. Zmiana wersji parsera wymaga sprawdzenia mapowania, nie resetu odbiorów.

## 3. Zależności i propagacja

Krawędź kierujemy od jednostki używającej do jednostki używanej. Typy: proof, definition, notation, compilation, thematic; pochodzenie: jawny odsyłacz, rozpoznanie składniowe, potwierdzenie audytora. Nie utożsamiać wszystkich ref z zależnością dowodową. Nieznany typ i nierozwiązane odwołanie pozostają otwarte. Rejestrować również niejawne użycia oraz zewnętrzne źródła i wspólny kontekst (makra, preambuły, konwencje, importy).

Zmiana jednostki uruchamia odwrotną osiągalność w grafie dla dotkniętych wymiarów. Krawędź tematyczna sama nie zeruje stabilizacji. Zmiana kompilacyjna może wymagać jedynie CI/PDF; zmiana hipotezy lub znaczenia symbolu wymaga oceny wszystkich osiągalnych użytkowników. Cykle dowodowo-definicyjne zgłosić do rozstrzygnięcia; cykle tematyczne dozwolone. Brak kompletnego grafu nie pozwala potwierdzić braku wpływu.

## 4. Przejścia i historia

- Identyczny blob i nierozpoznane zależności: brak automatycznego PASS.
- Zmiana treści: kandydat do rewalidacji; klasyfikacja przez właściciela. Istotna korekta teorii zeruje stabilizację zmienionej jednostki (2+1), przykładu (1+1). Jednostki zależne ocenić stosownie do rzeczywistego wpływu.
- Zmiana techniczna/redakcyjna bez zmiany znaczenia: zachować odbiory dopiero po udokumentowanym porównaniu i odbiorze właściwego zakresu technicznego.
- E3 i DG-01 wymagają kompletnego pokrycia odpowiednich jednostek oraz właściwych CI/PDF. Audyt przyrostowy nie omija istniejących bramek. Wyjątki dla istniejącego materiału zgodnie z AGENTS.md §5.3–5.4.
- Rozdział z ważnym historycznym odbiorem bez inwentarza jednostek nie traci odbioru automatycznie. Nie rozbijać retrospektywnie jednego raportu na fikcyjne odczyty. Przy następnym uzasadnionym audycie dołączyć mapowanie udokumentowanego zakresu.
- Wznowienie z innego czatu: przypięty commit, jednostki i ich wersje, etapy, otwarte diagnostyki, zależności, następne zadanie; porównać z aktualnym HEAD przed zapisem.

## 5. Kolejność implementacji

A. Read-only extractor: przypięte drzewo, rzeczywiste makra/środowiska, zakresy i niepokryte fragmenty, bez zmian TeX i statusów.
B. Porównanie dwóch migawek: jednoznaczne etykiety, kandydaci do dopasowań, dodania/usunięcia/zmiany i nierozpoznane przypadki.
C. Pilot na kilku istniejących rozdziałach o różnej strukturze (proponowane AA-01, AM1 i AT), ręcznie zweryfikowany pod kątem pominięć. Nie jest to nowy audyt matematyczny.
D. Typowany graf i kolejka wpływu z wyjaśnieniem ścieżki propagacji; testy z niekompletnym grafem.
E. Uzgodniona kompatybilna integracja z kanonicznym modelem i narzędziem audit_registry_view.py. Dopiero po odbiorze pilota można automatyzować podpowiedzi zakresu bieżącym czatom.

## 6. Minimalne kryteria odbioru prototypu

- Wszystkie bajty źródła są przypisane do jawnych zakresów, kontekstu lub diagnostyki; żadne nieznane środowisko nie znika.
- Zagnieżdżone środowiska, escaped %, komentarze, verbatim/listingi, wielowierszowe polecenia, makra i niezbilansowana składnia mają testy; przypadki nierozpoznane nie mogą dawać pozornie kompletnego pokrycia.
- Dodanie sekcji przed jednostką nie powoduje zmiany trwałej tożsamości etykietowanej jednostki; zmiana położenia nieetykietowanej wymaga bezpiecznego dopasowania.
- Zmiana samego dowodu jest wykrywana osobno od hipotez; zmiana wspólnej konwencji N nie jest ignorowana.
- Powielona etykieta, dwa identyczne dowody bez etykiet, brak dowodu, zmiana właściciela, rozdzielenie jednostki i przeniesienie rozdziału nie skutkują automatycznym przypisaniem akceptacji.
- Przechodnia propagacja wykrywa zależności dowodowe i definicyjne; odróżnia czysto tematyczne i kompilacyjne.
- Deterministyczny wynik na tym samym commicie i wersji parsera, bez modyfikacji rejestrów i źródeł; brak awansu statusu nawet przy kompletnym dopasowaniu.

Stan: kontrakt projektowy, bez implementacji i bez odbioru wykonawczego. Nie modyfikowano istniejących rejestrów, rozdziałów ani workflow. Następny krok: rozpoznanie rzeczywistych środowisk LaTeX i parsera używanego przez aplikację, następnie minimalny ekstraktor na osobnej gałęzi.
