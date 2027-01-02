# AF — zatwierdzony plan rozbudowy i renumeracji (27 XII 2026)

Zakres uzgodniony z Dariuszem o 08:42 i zatwierdzony o 08:43 CET.
Audytować istniejące rozdziały i dodać sześć nowych, zachowując istniejące
dowody i etykiety; numeracja docelowa 01–22 bez luk.

| Numer docelowy | Dotychczasowy numer / nowe opracowanie | Zakres |
|---|---|---|
| 01–05 | 01–05 | TVS, konstrukcje, zupełność, ograniczoność, lokalna wypukłość |
| 06–09 | 06–09 | Hahn–Banach, separacja, zbiory polarne, topologie słabe, zwartość i topologia Mackeya |
| 10–13 | 10–13 | przestrzenie beczkowe, bornologiczne, Frécheta, główne twierdzenia, Banach i Hilbert |
| 14 | 26 | refleksywność, zwartość słaba, jednostajna wypukłość |
| 15 | nowy | James, Krein–Šmulian, Krein o domkniętej otoczce wypukłej zbioru słabo zwartego, słaba zupełność ciągowa |
| 16 | nowy | słabo zwarte operatory, Gantmacher, Dunford–Pettis w L¹, własność Dunforda–Pettisa |
| 17 | 27 | bazy Schaudera, układy biortogonalne i zbieżność bezwarunkowa |
| 18 | nowy | podprzestrzenie dopełnialne, ciągi bazowe, Bessaga–Pełczyński, Rosenthal |
| 19 | 28 | własności aproksymacji |
| 20 | nowy | kraty Banacha: porządek, norma, ideały, przestrzenie sprzężone, ciągłość porządkowa |
| 21 | nowy | operatory dodatnie na kratach, moduł przy właściwych założeniach, Krein–Rutman |
| 22 | nowy | typ i kotyp, sumy Rademachera, Kahane, Lᵖ i ℓᵖ |

Nie powielać: AM2-19 Arzeli–Ascolego; ME-08,14–15,21 całkowanie i przestrzenie Lᵖ
oraz Riesz–Markow–Kakutani; RTPC-22–29 całki wektorowe, mierzalność Pettisa,
Orlicz–Pettis; HA-10/19/23 interpolacja i Chinczyn, DT-13/17–20
interpolacja zespolona, przestrzenie Montela, nuklearność i iloczyny tensorowe;
RP nierówności probabilistyczne; GWY-27 Dvoretzky–Milman; OP teoria operatorów,
spektralna i algebry operatorów; RRC-11 Lax–Milgram; FSG-03 podprzestrzenie
dopełnialne w geometrii rozmaitości. W AF-18 rozwinąć strukturę przestrzeni
Banacha i zastosowanie do ciągów bazowych, nie definicje od nowa.

## Renumeracja i odbiór
PDF zawiera luki, ponieważ w źródłach istnieją jawne setcounter{section}
z wartościami 25, 26 i 27. Również historyczne nazwy plików i identyfikatory
czytnika FA-26, FA-27, FA-28 wymagają migracji. Uzgodnić liczniki z numerami
docelowymi (13, 16, 18), a w nowych rozdziałach z ich numeracją.
Przygotować migrację atomową: FA-26→FA-14, FA-27→FA-17, FA-28→FA-19.
Nowe rozdziały mają numery docelowe 15,16,18,20,21,22. Przed przełączeniem:
spisać wszystkie etykiety trzech przenoszonych rozdziałów i ich bloby,
utworzyć aliasy kwalifikowane w aktywnym rejestrze, nie naruszyć aliasów
dawnych FA-14…25 prowadzących do RTPC/DT/OP/FSG. Każda para (dokument, etykieta)
ma zachować swój cel; nie stosować ślepego globalnego zastępowania numerów.
Zaktualizować źródła odsyłaczy i ich tekst widoczny, master, books.json,
metadane audytu i inwentarz, CI/testy, katalog ilustracji (w tym FA-26) i
manifest końcowy. Zachować nazwy plików ilustracji, zmienić przypisania.
Sprawdzić również aliasy przy nowo zajętych numerach i brak konfliktu z
historycznymi kluczami; porównać listę etykiet przed/po i testy resolvera.
Nie publikować pustych rozdziałów ani tymczasowych zduplikowanych numerów;
przełączenie po przygotowaniu nowych rozdziałów i weryfikacji kompletności.

Kolejność prac: audyty 01–13, obecny 26, nowe 15–16, obecny 27, nowy 18,
obecny 28, nowe 20–22. Odbiory matematyczne, DG-01 i E3/R3/S3 według
standardów, lokalne testy, następnie CI, resolver, PDF, rejestry i manifest.
Zwrócić użytkownikowi tylko końcowy pełny PDF.
