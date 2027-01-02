# GMK-INV01 — dodatkowy audyt i położenie w skrypcie, 22.12.2026
Baza gałęzi draft/geometrie-modelowe: b0f0a19863afa557cc604417caa43c6b0aec520c.
## Odbiór
Na życzenie autora wykonano dwa nowe niezależne pełne odczyty (matematyka oraz hipotezy/semantyka i ilustracje) i osobny audyt pokrycia oraz zależności. Nie wykryto błędnych twierdzeń. Uzupełniono konforemność dokładnie w biegunie rzutu, rachunek różniczki inwersji, definicje, konstrukcję i kierunki kąta. Uwzględniono istniejące rozdziały AZ1-01, AZ1-04, AZ1-10, AZ1-26. Nowe wyniki: okręgi Apoloniusza i ortogonalne pęki, pełna grupa biholomorfizmów sfery, iloczyn półprosty i stabilizator nieskończoności, odległość inwersyjna uogólnionych okręgów (także proste, styczność w nieskończoności), pełność stabilizatorów metrycznych. Dwa lokalne odczyty delty potwierdziły twierdzenia po korekcie symboli; włączono siódmy rysunek.
## Zależności i układ
Po ustalonym wcześniej GMK-30 (porównanie geometrii) wstawiono GMK-INV01 jako osobną część przed afiniczną. Konsekwentnie wykorzystuje sferyczną i hiperboliczną, nie wymaga wcześniejszej geometrii rzutowej; dwustosunek zespolony jest samodzielny. Krótkie dowody pełności izometrii sfery i dysku usuwają logiczne zależności od późniejszego programu Kleina. GMK-38,42,43,44 otrzymały tylko odsyłacze i uzupełnienia grupowe; nie ponawiano ich niezmienionych dowodów. Zachowano wszystkie identyfikatory źródłowe. Po włączeniu części eliptycznej docelowo ponowna harmonizacja numeracji.
## Kontrole
3000 nowych prób delty (nie powtarzano 6000 wcześniejszych): 1000 Apoloniusz/pęki, 1000 odległość inwersyjna, 1000 PSU(2). PASS.
Reader: 47 dokumentów, 2337 obiektów, 828 etykiet, 737/737 odsyłaczy, zero duplikatów, błędów i ostrzeżeń. Odbiór lokalny bez produkcyjnego CI i bez integracji do ITER6.
## SHA256 źródeł
d068d8745257d9ec9fa90ad8c2c5d94e9ce2395da926826228bcfee74127531a  INV01-geometria-inwersyjna-i-mobiusa.tex
ebc4e6d7afaad2790dfe3afbbe19d0396f11af7a6ff94711d1d35631079f5f4a  38-dwustosunek-i-czworka-harmoniczna.tex
b6cda11ffc67f286b7d815aa37fdd8df5668c2ddebf1b238fed7dfef65083b63  42-program-erlangenski.tex
5e7fd3e7baabb33ca6f30bce7ad5a46c9920e1d962e7049c70e4e4ce87c27444  43-geometrie-modelowe-jednorodne.tex
32dc2092306dee361bbc2fa6db0fd2d30c204c1bae18a14e0c3da09a20dd35d8  44-klasyfikacja-izometrii-i-podobienstw.tex
283ab16498ab72afd16d955f05a519d3b2aa15fd3b379db84a87a606ea1e77d8  podglad-01-46-INV01.tex
0d393106bdf062e7d047149d5d59a3cef9f43a409095c291835b935c725dd4a1  plan_geometrii_plaszczyzn_i_kleina.md
## PDF
473 strony, rozdział 31 (GMK-INV01) od s. 301 do s. 315; s. 316 rozpoczyna część afiniczną. 1102 linki, zero błędnych, brak widocznych komend TeX oraz dawnej terminologii. Ponowny skład po przeniesieniu i rozszerzeniu: brak przepełnień, nierozwiązanych odsyłaczy i żądania ponownego składu. Obejrzano wszystkie strony nowego rozdziału wraz z siedmioma ilustracjami, układ części i tabele w części Kleina. Zmiana kolejności jest odzwierciedlona również w spisie treści; identyfikatory źródłowe pozostały dotychczasowe.
