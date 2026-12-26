# AP-01–04 — przygotowanie fizycznych źródeł kandydata, partia 28

AP-owner; aktualna przypięta migawka ITER6 e38c5c226c3e8b2974a79c0173db1a9d22c31c36, poprzedni kandydat 3b3d0fdc77d97267ead4182b8035bf489f60c73d. AGENTS c986033eb86f74a4a31aa0442d92f5ed8ac9d6d1. Przydział ograniczony, zapisany w trzech planach. W porównaniu od podstawy kandydata 6c4970227ad97c3407e9f95bc0d921417df45d71 do migawki: 18 commitów, 15 zmienionych ścieżek (w tym 3 aktywne TeX AM2-12/17/21). Na tej migawce sprawdzono 8/8 źródeł AA/ALG i 4/4 szkice względem raportu 26. Alias bazowy 34106c0b3626abc4658534b90c8f21454671bfa6 bez zmian; propozycja: 93 klucze kwalifikowane, 82 cele, 5 przepięć i 5 nowych aliasów źródłowych. Przyrostowy skan 164 argumentów ref/eqref/autoref/pageref/atlasref z tych 3 aktualnych plików: 0 trafień względem przenoszonych etykiet. To kontrola leksykalna, nie resolver.

## Częściowe przygotowanie fizycznych źródeł
Na gałęzi kandydata wprowadzono cztery dokładne bloby odebranych szkiców w docelowych ścieżkach chapters/pl/commutative_algebra/:
- 01-idealy-pierwiastniki-i-spektrum.tex — e3d64f8e2fcc48ece1747bbde75e5d6351a7048c
- 02-lokalizacja-pierscieni-i-modulow.tex — 8e3db6109456cea2e30f50360be24672cff09d8e
- 03-noetherowskosc-i-twierdzenie-hilberta.tex — fab27aff85f00ad8f51f064afce1b47192234ec9
- 04-pierscienie-artinowskie-lokalne-i-lemat-nakayamy.tex — 2b155a23e66525c6cdf9781efb5522801e7d97f2
Nie zmieniono treści, nie usunięto szkiców, zachowano dowody lokalnego odbioru z 26. Drzewo kandydata oparte na aktualnej migawce ITER6, z zachowaniem raportu 27 oraz historii kandydata. Nie modyfikowano aktywnych AA/ALG, ich etykiet, planów innych właścicieli, katalogu, masterów, rejestrów i aliasów. Stan przejściowy: fizyczne kopie w kandydacie nie są aktywacją i mogą kolidować ze starymi etykietami do chwili wycofania ich dawnych właścicieli; nie integrować ani nie uznawać za gotowy do kompilacji.

Następnie przygotować na kandydacie zachowane źródła AA-12/13/14/23/24 oraz ALG-00/01/04 zgodnie z ochroną jednostek z raportów 12, 18–20, 26; zachować 170 pozostałych etykiet, odroczone jednostki AA-13 i chronione argumenty. Uzgodnić nawigację AA-12/14, importy, rejestrację AP, aliasy, testy i manifesty; przed integracją ponownie sprawdzić bloby aktualnego ITER6 i właścicieli importerów. Nie wykonano resolvera, testów, CI/PDF; żadnego formalnego awansu statusu. Brak checkoutu wykonawczego.
