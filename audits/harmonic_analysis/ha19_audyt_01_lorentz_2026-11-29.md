# HA-19 — audyt 01, przestawienia i przestrzenie Lorentza
Źródło robocze: drafts/pl/harmonic_analysis/19-przestrzenie-lorentza-i-interpolacyjne.tex. Blob po poprawkach 5c0cf65fefbd3bee696eeef8a625d396b76cd205, commit cf042a187576edcddd2df0379259d739341a490b.

Zakres: od definicji przestawienia do twierdzenia o zupełności, 13 przeniesionych etykiet. Sprawdzono równość funkcji rozkładu, tożsamości warstwowe, quasi-nierówność trójkąta dla q<1 oraz q>=1, zanurzenia i ścisłość (osobliwości potęgowe/logarytmiczne), nierówności Hardy'ego–Littlewooda i Höldera, formułę infimum całkowego przestawienia, równoważną normę dla p>1 i q>=1, Fatou oraz zupełność przez podciąg i sumowalność miar zbiorów wyjątkowych.

Poprawki: jawna mierzalność i niezależność reprezentanta, dowód prawostronnej ciągłości f*, równość supremum i supremum istotnego, doprecyzowanie zakresu p dla q nieskończonego, uzasadnienia operacji na progach i jednorodności, konwencja iloczynów nieujemnych, dodatnia określoność normy i mierzalność granicy w dowodzie zupełności. Nie dodano nowych etykiet ani tematów. Wszystkie 29 etykiet całego kandydata zachowano. Stos środowisk sprawdzony dla audytowanej części. Kompilacja jeszcze nie wykonana; pozostały metody K/J, Holmstedt i Marcinkiewicz, kontrola aliasów, walidator i CI.

## Osobny bloker HA-17
CI aplikacji 46283035696, job 141409717482: 1 nierozwiązany odsyłacz z HA-17, RRC-10::thm:pde10-Sobp. Rejestr application/backend/latex_parser.py mapuje partial_differential_equations na PDE. Poprawiono na PDE-10 w commicie d2251eeb836b5d4c60ff0b7978fe3a222c2b1b79; etykieta celu istnieje. Nie zmieniono dowodów HA-17. Ponowne CI wymagane. Wcześniejszy preflight błędnie przyjął ręcznie skonstruowaną mapę prefiksów zamiast rejestru aplikacji.
