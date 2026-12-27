# Etap 73 — rozdział GW-28–30 pomiędzy DG4 i TD4 oraz pierwsze źródła

27.12.2026. Podstawa odczytu: ITER6 `63b64382da72dacfb843e590fb73208c1302dc08`. Podstawa zapisu: `2654bcb7fbc8d390666c4d88ab8d9f0cb28a1d89` (trzy równoległe commity poza zakresem źródeł DG/TD). Status: nieaktywne kandydaty i fragmenty, bez formalnego odbioru.

## Źródła przypięte do odczytu

| Źródło | Blob | Wiersze | Etykiety | TikZ |
|---|---|---:|---:|---:|
| GW-28 | `b3526526cf642ec40a86e81898cfd0966fd1a12b` | 935 | 16 | 1 |
| GW-29 | `31534468274cc60be2f0c715ff39b1aabeb3dd4f` | 1133 | 20 | 1 |
| GW-30 | `cf99ede6069f6c6278a2dbe05e86bcbbd0b77fdc` | 1274 | 26 | 2 |

Historyczne raporty GW-28/29/30 z 25.12: `0850d97e0f20d9e44090c78923e185c313263fb1`, `e1dc9d64b913c78bab61de6aa2f961efd68870e8`, `6caa0af48bbbd8310b37d08f79e599467d79b59a`. Zachowano ich statusy bez ponawiania niezmienionych dowodów. Archiwum R28 (679–817): `1e39f9c86340a5aa8259f8a8635ee278db8bf2cc`; R36 (223–265): `50020b7831c790ed449d2c007e639a1dc23206f6`. Aktywna kotwica AT-11: `86ce39eb155ae126f3da4c4a03d806e0618a2f0a`.

## Rozdział materiału

17 rozłącznych zakresów pokrywa wszystkie wiersze przypiętych źródeł (łącznie z końcowym pustym wierszem). Każda z 62 historycznych etykiet ma dokładnie jednego docelowego właściciela; szczegółową mapę zapisano w rejestrze migracji.

| Źródło | Wiersze | Właściciel | Stan |
|---|---:|---|---|
| GW-28 | 1–13 | DG4-09 | złożono fragment |
| GW-28 | 14–68 | DG4-01 | złożono fragment |
| GW-28 | 69–107 | TD4-02 | złożono fragment |
| GW-28 | 108–110 | DG4-09 | złożono fragment |
| GW-28 | 111–167 | DG4-04 | złożono fragment |
| GW-28 | 168–381 | DG4-09 | złożono fragment |
| GW-28 | 382–426 | DG4-11 | oczekuje |
| GW-28 | 427–561 | DG4-12 | oczekuje |
| GW-28 | 562–850 | DG4-14 | oczekuje |
| GW-28 | 851–935 | TD4-14 | oczekuje |
| GW-29 | 1–328 | DG4-10 | oczekuje |
| GW-29 | 329–374 | DG4-09 | złożono fragment |
| GW-29 | 375–601 | DG4-10 | oczekuje |
| GW-29 | 602–1133 | DG4-11 | oczekuje |
| GW-30 | 1–205 | DG4-09 | złożono fragment |
| GW-30 | 206–983 | DG4-10 | oczekuje |
| GW-30 | 984–1274 | DG4-11 | oczekuje |

| Właściciel | Etykiety GW przypisane | Fizycznie w kandydatach |
|---|---:|---:|
| DG4-01 | 1 | 1 |
| DG4-09 | 13 | 13 |
| DG4-10 | 25 | 0 |
| DG4-11 | 15 | 0 |
| DG4-12 | 3 | 0 |
| DG4-14 | 4 | 0 |
| TD4-14 | 1 | 0 |
| Razem | 62 | 14 |

## Pierwsze źródła

| Właściciel | Plik | Blob | Etykiety | Lokalne | Kwalifikowane | TikZ |
|---|---|---|---:|---:|---:|---:|
| DG4-01 | [DG4-01-kandydat-formy-samodualne.tex](DG4-01-kandydat-formy-samodualne.tex) | `b4c28ff54afab961687bfaf31506131e88229aa8` | 7 | 1 | 2 | 1 |
| DG4-04 | [DG4-04-kandydat-struktury-spinc.tex](DG4-04-kandydat-struktury-spinc.tex) | `aa6461568d24db81be71dd4a7bf3df2450680914` | 2 | 0 | 2 | 0 |
| TD4-02 | [TD4-02-fragment-klasy-charakterystyczne-GW28.tex](TD4-02-fragment-klasy-charakterystyczne-GW28.tex) | `8e0208cdc2e3977c3f03b096a503c8517d604293` | 1 | 0 | 0 | 0 |
| DG4-09 | [DG4-09-kandydat-rownania-seiberga-wittena.tex](DG4-09-kandydat-rownania-seiberga-wittena.tex) | `214853db7ec8f96df7630b11f3c8b6579ab46023` | 14 | 10 | 7 | 0 |

DG4-01: połączono opis GW-28 i R28, dowód harmonicznego rozkładu, bazę form oraz przykład dwóch sfer. Pięć etykiet R28 i jeden blok TikZ zachowano (blok identyczny bajtowo). DG4-04: wydzielono dane Spin^c i operator Diraca; nie jest to kompletny rozdział o strukturach spinowych. TD4-02: fragment klas charakterystycznych, przeznaczony do późniejszego włączenia. DG4-09: połączono równania GW-28, normalizację Clifforda i oszacowanie Weitzenböcka GW-30, wniosek GW-29 o ograniczeniu spinora oraz indeks. Duplikat dowodu oszacowania zastąpiono wnioskiem z mocniejszego twierdzenia, zachowując starą etykietę i treść. Kotwica R36 `sec:sw-wprowadzenie-cztery` (zaplanowana w etapie 67) fizycznie znajduje się przy równaniach; nie dublowano skróconego opisu R36. Historyczna kotwica rozdziału GW-30 znajduje się przy sekcji analitycznych fundamentów, dalsze odsyłacze będą kierowane do właściwych jednostek DG4-10/11. Konwencje C_k ze wstępu GW-30 należy rozliczyć w DG4-10.

## Kontrola delty

24 unikatowe etykiety (14 z GW, pięć z R28, jedna z R36, cztery nowe), 11/11 lokalnych wystąpień, 11/11 kwalifikowanych źródłowo: dwa do aktywnego AT-11, pięć do niniejszych kandydatów i cztery do przyszłych właścicieli, których etykiety obecnie istnieją jedynie w źródłach GW. Środowiska zbilansowane. Cztery oryginalne rysunki GW-28–30 oczekują na migrację, jeden rysunek R28 już zachowany. Kontrola strukturalna i źródłowa; nie jest to odbiór matematyczny, techniczny ani produkcyjny. Bez CI/PDF, zmiany manifestu, produkcyjnego resolvera i formalnego awansu. Liczba całkowicie złożonych źródeł residualnych wciąż 6/16; 48/62 etykiet niniejszej partii czeka na fizyczne przeniesienie.

## Następnie

1. DG4-10/11: złożenie konfiguracji, linearyzacji, przekrojów lokalnych, symbolu, zwartości, regularności, ścian i orientacji. Uzgodnić odwołania między dowodami GW-29 i GW-30, bez cyklicznej zależności i bez dublowania pełnych dowodów.
2. DG4-12/14 i TD4-14: podstawowe klasy, rozdmuchanie, egzotyczne struktury i ilustracje; porównać zakres z istniejącymi DG4-13/15 oraz TD4-09, nie dublować definicji. Rozliczyć zewnętrzne GW-66.
3. Po złożeniu audyt wyłącznie wymaganej delty i brakującego pokrycia. Zachować dotychczasowe odbiory.
