# AZ1-24 — audyt naprawczy sekcji 1

12.12.2026. Wejście 166e29d58ff9f044bdde26f8bbfdd0314dbc3f4d, stary blob ec10f7e3206bd371e2705720567123e27247afe7, nowy blob 6d2e4f9770c87852ef46f9b063514958d04f5f0d. Odczyt AGENTS na kandydacie oraz ITER6, standardów DG-01, DK-01, E3 i CI. 5/5 blobów zależności zgodnych z poprzednim raportem; 8/8 kwalifikowanych celów istnieje. Nie uruchomiono resolvera ani kompilacji.

## Wykryte i poprawione braki

1. S3-01: χ przed użyciem; R3-01: miara Diraca
2. S3-02: typ logarytmu
3. S3-03: typ I oraz miara produktowa przed użyciem
4. S3-04: typ przedłużenia i dobrze określona dziedzina
5. R3-02: dowód miarowości przedłużenia
6. S3-05: jawne kwantyfikatory
7. S3-06: oznaczenie metryki produktowej
8. J-01: nieostra
9. S3-07: typ stałej Robina i pojemności
10. S3-08: typ i rozszerzenie exp

10 lokalnych grup poprawek, bez zmiany definicji energii, stałej Robina, pojemności lub miary równowagi. Nie zmieniono etykiet ani wyników twierdzeń. Nie dodano przykładów.

## Pokrycie R3/S3 i dowodów

- Kontekst sekcji: K niepusty zwarty, sigma-ciało borelowskie, P(K), miara Diraca. S3: χ przed pierwszym użyciem, jawna dziedzina; R3: przeliczalna addytywność i masa 1 Diraca. Naprawiono.
- az1:def:logarithmic-energy i tekst po definicji: typ jądra i energii; mierzalność produktu wynika z przeliczalnej bazy i ciągłości rzutów. L≥−c_K także na przekątnej; skończona całka części ujemnej daje dobrze określoną energię. K jednopunktowy nie wymaga dzielenia przez średnicę. R3: bez dalszych defektów; S3: uzupełniono typ i kolejność.
- az1:thm:energy-logarithmic-potential (dowód 1/3): B∩K borelowski przez ciągłość włączenia; przeliczalna addytywność przedłużenia wykazana; skończoność i skupienie na K pozwalają zamienić domknięte aproksymanty na zwarte, a ME-20 daje regularność. Dla L+c_K≥0 Tonelli stosowalny; całka na C równa całce na K, minus znak potencjału z AZ1-22. Obie strony mogą być +∞, odejmowana stała jest skończona. R3: uzupełniono dowód miarowości; S3: typ przedłużenia uzupełniono.
- az1:thm:logarithmic-energy-lsc (dowód 2/3): L_m ciągłe także na przekątnej dzięki stałości w otoczeniu; −c_K≤L_m, wzrost i granica poprawne. Zbieżność h_j punktowa z definicji wąskiej zbieżności, jednostajna przez wspólną ciągłość i skończone pokrycie. Fubini stosowalny dla ograniczonego jądra i miar probabilistycznych; rozkład różnicy całek na normę supremum i całkę h poprawny. Przejście do liminf i MCT dla L_m+c_K nie wymaga skończoności I. R3: bez defektów; S3: jawne typy i indeksy uzupełnione.
- az1:def:logarithmic-capacity: dziedzina rodziny zbiorów zwartych, w tym pusty, jawne przeciwdziedziny; V ograniczona z dołu dla ustalonego K, więc cap skończona, także gdy V=+∞; przypadek cap=0 oznacza wszystkie energie nieskończone. Definicja miary równowagi ograniczona do skończonego infimum, nie zakłada jednoznaczności. R3: bez dalszych defektów; S3: uzupełniono.
- az1:thm:equilibrium-measure-existence (dowód 3/3): V rzeczywista z cap>0, istnieje ciąg z dokładnością 1/j, K zwarty metryczny spełnia hipotezy ME-22, podciąg zbieżny do probabilistycznej miary, półciągłość i definicja infimum dają równość. R3/S3: bez defektów. Brak miary probabilistycznej na pustym zbiorze, przy pojemności zero nie wyróżnia się miary o skończonej energii.

Audyt naprawczy: 3/3 dowody, 5/5 numerowanych jednostek (2 definicje, 3 twierdzenia), kontekst i tekst ciągły. R3/S3 po poprawkach wymagają czystego odczytu na nowym blobie; nie nadano stabilizacji, formalnego DK-01, E3 ani DG-01. Kontrola statyczna etykiet, środowisk i nawiasów PASS. 8/8 odsyłaczy kwalifikowanych i 1/1 lokalny cel istnieją. Szkic nieaktywny, bez zmian ITER6 i rejestrów centralnych; pełna historia archiwalna otwarta. Następnie sekcja 2: energia wzajemna, dodatnia określoność energii różnicy miar o równej masie, jednoznaczność miary równowagi, a potem Frostman; stabilizacja po domknięciu zakresu szkicu.
