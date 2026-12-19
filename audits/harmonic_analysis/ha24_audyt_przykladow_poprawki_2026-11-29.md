# HA-24 — domknięcie dwóch uwag kontroli przykładów

Pierwszy przebieg 46303789560, job 141474439932: wszystkie 14 kroków success, w tym AF/DT/HA, końcowy log, TOC, graf i testy migracji. Dotyczy blobu 94bc3796505b81bf5a0539d8f46f70731759fc3f. PDF jeszcze nie obejrzano.

Poprawiony blob cf7baee8bc5a0f317e4a38bbfd83c920a82ceb62 (2666 wierszy, 31 etykiet), commit 80c18842baea71505dd0d1cf2c217cb7e179741e; źródło i pin workflow zmieniono atomowo. 
- ex:ha-bf-shifted-partition: jawne majorowanie składowe zamiast sugerowania równości.
- ex:ha-bf-zygmund-lacunary: dla b_n=2^{-n}/k, h_n=b_n e_1, j≤n argument cosinusa w całce k-krotnej mieści się w [0,1], stąd wkład każdego j po podzieleniu przez b_n^k co najmniej 1/2. Ogon j>n jest ograniczony przez 2^k b_n^{-k} sum 2^{-jk}=k^k/(1−2^{-k}); iloraz różnicowy rzędu k dąży do nieskończoności od dołu. Poprawne także k=1. Ciągłość pozwala oszacować normę istotną wartością w zerze. Dowodzi to bezpośrednio tezy uwagi o rzędzie różnic. 
Kontrola środowisk i etykiet PASS. Nie zmieniono innych dowodów. Po zmianie źródła poprzedni PASS nie wystarcza do odbioru; ponowna kompilacja, kontrola wizualna aktualnego PDF i pełny odczyt kontrolny pozostają wymagane. E3 nie przyznano.
