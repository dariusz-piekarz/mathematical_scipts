# OP — kontrola przekrojowa CA/SCV, 04.12.2026

Odbiór rozdziałowy OP01–28 według dotychczasowych raportów zamknięty raportem OP28 w 6c63ef8. Nie oznacza domknięcia zależności ani formalnego statusu w centralnym rejestrze. W drzewie gałęzi istnieje 28 aktywnych źródeł i dla każdego znaleziono raport odbioru. Ostatni artefakt OP 15839204712, 196 stron, CI OP 47332364590 success; aplikacja na tej rewizji cancelled.

Porównano plan docs/pl/plan_teorii_operatorow.md z przeszukaniem tekstu wszystkich 28 aktywnych źródeł. Potwierdzono zasadniczą mapę zależności; kontrola słów kluczowych nie jest dowodem wyczerpującego pokrycia wszystkich użyć.

| OP | Właściciel przyszłego wyniku | Zależność |
|---|---|---|
| 09 | CA | Liouville (ok. l. 121), maksimum, holomorficzność granicy, Cauchy na pierścieniu (259). Dowody rezolwenty i wzoru Gelfanda w OP. |
| 10–11 | CA pośrednio przez OP09 | Holomorficzność rezolwenty i lokalne rozwinięcia OP11 (215–237). |
| 12 | CA | Cauchy na konturach wielokątnych (117,187,405–411,487), całki, indeks krzywej, Laurent i deformacja konturu; rachunek operatorowy w OP. |
| 13 | CA pośrednio przez OP09/12 | Rachunek holomorficzny i porównanie z ciągłym (241,442–458). |
| 19–21 | CA | Maksimum, rozwinięcia Taylora, automorfizmy dysku, Hardy, H-infinity, oszacowania Cauchy'ego; dowody operatorowe i Pick w OP. |
| 22–23 | CA/SCV | Iterowana zasada maksimum na polidysku, Schwarz–Pick na przekroju; dylatacje i kontrprzykłady w OP. |
| 24 | SCV | Szeregi wielowymiarowe, rachunek na polidysku, pełny ogólny rachunek Taylora odłożony; dobór narzędzi SCV zależny od wybranego dowodu. |
| 25–26 | CA/SCV | Hardy i Bergman, Schwarz, holomorficzność, kula, jądro Poissona na okręgu; RKHS, DA i modele w OP. |
| 27 | CA/SCV | Funkcje Schura, Schwarz i wielowymiarowy rachunek potęgowy; realizacje i interpolacja Aglera w OP. |
| 28 | CA/SCV | Automorfizmy kuli, Schwarz–Pick, Cauchy, problem Gleasona, trójpunktowa interpolacja na polidysku. HRS i Knese przytoczeni bez dowodu. |

W OP01–08,14–18 nie wykryto osobnej zależności CA/SCV w skanie. OP15 korzysta z istniejących odsyłaczy DT-11 o transformacji Fouriera; nie zaliczamy ich do CA/SCV. Nie mylimy nierówności Cauchy'ego–Schwarza i warunku Cauchy'ego z analizą zespoloną.

Bloker: brak aktywnych katalogów rozdziałów CA i SCV. Istnieje jedynie zachowany materiał docs/pl/complex_analysis_materials/zespolone-funkcje-elementarne.tex; README wyraźnie wskazuje brak włączenia do aktywnego tomu oraz konieczność rozwiązania zależności od AM II 36. Nie tworzymy fikcyjnych etykiet. Zgodnie z planem: najpierw aktywacja CA, później rdzeń SCV, następnie rzeczywiste odsyłacze oraz stabilizacje wyłącznie zmienionych źródeł.

Rozbieżność rejestrów (odczyt 04.12): global_detail_audit.json (blob c09ce011c2910fba5b1fceadc14db889d0bc403d) zawiera dla OP tylko 16 pozycji, wszystkie pending, a example_detail_audit.json (blob 58431dfce8fa4e8c5470fb77306fdb8d5e3da55c) zawiera 28 pozycji, wszystkie E0. audit_registry.json (20b63cf40c9efd9bfe9cae70b2c70ae7f4f0a2f4) zawiera 28 pozycji, ale nie odzwierciedla odbiorów. Należy uzgodnić każdy aktualny blob z dowodami raportowymi, CI i PDF, dopisać brakujące 12 rozdziałów M oraz przenieść potwierdzone E3. Nie nadawać automatycznie statusu verified DG-01 ani E3 na podstawie samego istnienia raportu. W tym kroku rejestrów nie zmieniano, aby nie nadpisać równoległych aktualizacji i nie oznaczać niezweryfikowanych pozycji jako PASS.

Status: odbiór rozdziałowy OP zakończony według raportów, mapa CA/SCV sprawdzona wstępnie, docelowe odsyłacze zablokowane brakiem aktywnych tomów, formalne uzgodnienie rejestrów i globalna walidacja aplikacji otwarte.
