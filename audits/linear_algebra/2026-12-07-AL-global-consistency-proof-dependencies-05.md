# AL — globalny audyt zależności dowodowych, partia AL-16–20 (07.12.2026)

Migawka 779f6f8bb0c6f890beba0c6564bbf389a21b08ae. Przed zapisem potwierdzono tożsamość 15 odczytanych źródeł AL (5 badanych i 10 wcześniejszych właścicieli etykiet) oraz pięciu źródeł AA/OP na 779f6f8bb0c6f890beba0c6564bbf389a21b08ae. Bez ponownego audytu matematycznego dowodów i przykładów.

| Rozdział | Dowody | Zwykłe odsyłacze w dowodach | Braki / do przodu |
|---|---:|---:|---:|
| AL-16 | 16 | 43 | 0 / 0 |
| AL-17 | 10 | 29 | 0 / 0 |
| AL-18 | 12 | 14 | 0 / 0 |
| AL-19 | 7 | 6 | 0 / 0 |
| AL-20 | 6 | 6 | 0 / 0 |
| Razem | 51 | 98 | 0 / 0 |

Skan środowisk proof bez komentarzy; weryfikacja rzeczywistych położeń i jednoznaczności etykiet w odczytanych źródłach. Wszystkie zwykłe odsyłacze poza dowodami również rozwiązują się do AL-01–20; nie ma odsyłaczy do późniejszych rozdziałów. Nie wykryto samoodwołań do etykiet bezpośrednio przylegających twierdzeń ani atlasref wewnątrz dowodów. Kontrola nie obejmuje wszystkich zależności niejawnych.

## Zależności i rozgraniczenie zakresów
- AL-16: eliminacja blokowa oparta o wcześniejszą teorię wyznacznika i macierzy odwracalnych. Osobliwe dopełnienie Schura korzysta z twierdzeń spektralnych AL-14, SVD i pseudoodwrotności AL-15; dodatniość blokowa z kontrakcją korzysta z poprzedniego kryterium uogólnionego Schura. Odwrotność w porządku Löwnera i iloczyn Hadamarda korzystają z wcześniejszego dodatniego pierwiastka. OP-02 wprowadza porządek operatorowy, OP-16 kontrakcje i operatory defektu; AL-16 zawiera samodzielny rachunek blokowy, a jego kontrakcje mogą działać między różnymi przestrzeniami skończenie wymiarowymi. OP-25 rozwija dodatnie jądra, a ich iloczyn punktowy dowodzi przez tensory wektorów reprodukujących. AL-16 dowodzi twierdzenia Schura bez tej konstrukcji, także z warunkiem ścisłej dodatniości. Związek zakresów już objaśniony w AL-16; zachować.
- AL-17: iloraz Rayleigha z AL-14 daje ekstrema na kompresjach, Courant–Fischer daje nierówności Weyla i przeplatanie Cauchy'ego; minimaks dla wartości osobliwych wykorzystuje Couranta–Fischera, a oszacowania sumy i iloczynu korzystają z niego. SVD AL-15 poprzedza nierówność śladową von Neumanna. Rayleigh jest przypadkiem skrajnych wartości własnych, a nie duplikatem pełnej zasady minimaksowej; zachować oba. Wcześniejszy Eckart–Young AL-15 korzysta z SVD i nie wymaga późniejszych twierdzeń AL-17 w swojej konstrukcji (jawne zależności bez odsyłaczy w przód).
- AL-18: Cayley–Hamilton korzysta z tożsamości macierzy dołączonej AL-06, rozszerzonej na K[t] przez dowód Laplace'a. Wielomian minimalny istnieje przed Cayleyem–Hamiltonem dzięki skończonemu wymiarowi End(V); rozkład pierwotny wynika z lematu Bézouta dla względnie pierwszych wielomianów. AL-19: postać Jordana wynika z rozkładu na uogólnione przestrzenie własne AL-18 i lokalnego twierdzenia o bazie operatora nilpotentnego. AA-17::aa:tw:pid-structure to ogólniejsze twierdzenie modułowe; AL-19 nie korzysta z niego w dowodzie. Zachować elementarną ścieżkę.
- AL-20: rzuty wielomianowe na uogólnione przestrzenie własne rozszerzają rozkład na rzuty ortogonalne z AL-14 bez założenia normalności; rzuty nie muszą być ortogonalne. Rozkład Jordana–Chevalleya konstruuje S i N z tych rzutów oraz rozkładu AL-18, nie wymaga pełnej postaci Jordana; jednoznaczność opiera się na przestrzeniach własnych S' i nilpotentności N'. Rachunek wielomianowy, a następnie analityczny korzystają z tej konstrukcji i skończonych rozwinięć lokalnych. OP-12 definiuje rachunek Dunforda całką konturową w algebrze Banacha; jego odsyłacz do AL-20 ma charakter tematyczny, nie jest przesłanką lokalnego dowodu. Zachować oba.

TeX niezmieniony. Jawna kontrola dowodowa AL-01–20: 20/27, 298 środowisk proof, 368 zwykłych odsyłaczy według dotychczasowych raportów. E3/DG-01 pozostają 27/27. Pełny audyt zależności niejawnych, dalsze rozdziały i uzgodnienia między skryptami otwarte. Nie ponawiano CI/PDF.
