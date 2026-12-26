# ALG-18 — lokalna stabilizacja 1/2 po odbiorze E3/DG-01

Data 2026-12-05. Aktualny blob e49feb3d9db6f111ce15db6dc76d3ebc7a49fcd1, poprzedni blob 1878bf93e36c8f971384c0b2abef522c19889302. Zakres: wyłącznie ga:ex:family-projective-conic, po korekcie bfa8243558b93d35ba8d495ffb920b14c2e09eea. Reguła ograniczenia ponownego audytu do zmienionej jednostki zgodna z aktualnym AGENTS.md i procedurami E3/DG-01. Odczyt bez zmian.

Sprawdzono całą jednostkę:
1. Redukcja XY=tZ² kończy się po min(a,b) krokach, a jednomian wiodący każdego niezerowego elementu ideału jest podzielny przez XY. Zatem standardowe jednomiany rzeczywiście tworzą bazę nad k[t]. Lokalizacja i podmoduł stopnia zero zachowują bezskrętność, więc kryterium PID stosuje się na wszystkich mapach afinicznych.
2. Dla dowolnego punktu bazy poza (t), także generycznego, a jest niezerowe w ciele reszt. Mapy X≠0 i Y≠0 są prostymi afinicznymi, pokrywają włókno i przecinają się w punkcie [1:a:1]. Gładkość i nieprzywiedlność wynikają z podanego pokrycia, również w charakterystyce 2.
3. Dla t=0 równanie XY=0 daje dwie proste; na Z≠0 pierścień jest k[x,y]/(xy), a przecięcie to punkt (x,y). Zweryfikowano źródłowy rachunek ALG-12: dokładnie dwa minimalne ideały pierwsze pod ideałem maksymalnym, wymiar Krulla 1, klasy x,y niezależne modulo kwadrat ideału maksymalnego, wymiar 2. Rachunek obowiązuje nad dowolnym ciałem, także nad domknięciem algebraicznym k. Wobec tego włókno geometryczne nie jest regularne, więc kryterium gładkości wyklucza gładkość włókna specjalnego.
4. Rachunek wymiarów składowych jednorodnych daje 2m+1; alternatywny rachunek przez dokładny ciąg dla dwóch prostych i ich punktu przecięcia ma poprawne znaki i dokładność, a skręcenie i addytywność charakterystyki Eulera prowadzą do tego samego wielomianu. Końcowy wniosek o zmianie gładkości i liczby składowych jest teraz w pełni uzasadniony.

Zależność zewnętrzna: chapters/pl/algebraic_geometry/12-morfizmy-schematow.tex, blob af684ec0835a528e895e07805d4a25257a7bdb53, oba cele ga:ex:flat-nodal-family i ga:thm:smooth-flat-geometric odczytane. Wewnętrzne kryterium PID i wcześniejsze wyniki o wielomianie Hilberta pozostają na tym samym blobie. 66 unikatowych etykiet, brak nierozwiązanych lokalnych odsyłaczy. Nie stwierdzono koniecznej korekty.

Wynik: lokalna stabilizacja 1/2. Zachowano poprzednią kontrolę 12 innych przykładów i 34 dowodów; nie powtarzano jej. Druga lokalna stabilizacja i sceptyczne potwierdzenie pozostają otwarte. Bez integracji, CI, PDF i formalnych statusów E3/DG-01.
