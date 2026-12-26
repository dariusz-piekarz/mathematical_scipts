# AL — globalny audyt zależności dowodowych, partia AL-01–05 (07.12.2026)

Migawka źródeł: 8ab88495f8681864e425a655b7e6d6584c14072a. Nie powtarzano dowodów 2+1 ani przykładów 1+1. Skan zwykłych odsyłaczy w środowiskach proof, bez komentarzy; sprawdzono właściciela etykiety i pozycję wystąpienia względem położenia etykiety, nie tylko numer rozdziału.

| Rozdział | Dowody | Zwykłe odsyłacze w dowodach | Odsyłacze do przodu / brakujące |
|---|---:|---:|---:|
| AL-01 | 24 | 20 | 0 / 0 |
| AL-02 | 16 | 14 | 0 / 0 |
| AL-03 | 17 | 15 | 0 / 0 |
| AL-04 | 15 | 20 | 0 / 0 |
| AL-05 | 10 | 13 | 0 / 0 |
| Razem | 82 | 82 | 0 / 0 |

## Zależności i porządek
AL-01: lokalna ścieżka rozpinanie → niezależność → Steinitz → skończona baza → Zorn. AL-02 korzysta z AL-01; AL-03 z AL-01/02; AL-04 z AL-01/03; AL-05 z AL-03/04. Wszystkie jawne zwykłe odsyłacze dowodowe w tej partii biegną do wcześniejszych etykiet. To kontrola jawnych odwołań, nie pełne rozstrzygnięcie zależności niejawnych ani samoodwołań poprzez wcześniejszą etykietę.

## Zależności między skryptami i nakładanie zakresu
Sprawdzono rzeczywiste definicje i twierdzenia w LST-26–28: lemat Kuratowskiego–Zorna, dobre uporządkowanie, operacje na mocach, przeliczalność par, Cantor–Bernstein, istnienie reprezentanta kardynalnego. LST-26 wskazuje AL-01 jako wzmocnienie przykładu istnienia bazy Hamela; AL-01 dowodzi rozszerzania rodziny niezależnej bez używania twierdzenia LST o bazie, stosując lemat Zorna. Dwukierunkowe odesłanie ma charakter tematyczny, nie jest kołowym dowodem. Oba wyniki zachować: LST jako zastosowanie AC, AL jako silniejsza własność rozszerzania. AL-02 jawnie korzysta z arytmetyki kardynalnej i odróżnia przypadek skończony bez AC. Odsyłacze AA-16 są porównaniem z modułami, a nie przesłanką lokalnych dowodów. AL-03 formułuje twierdzenie o izomorfizmie dla przestrzeni wektorowych samodzielnie, a odsyłacz do AA-16 wskazuje uogólnienie. AL-04 formułuje warunek rozwiązalności, AL-05 dostarcza algorytmiczne kryterium przez eliminację; nie identyfikować ich jako dokładnego duplikatu.

TeX niezmieniony. W badanym zakresie jawnych odsyłaczy brak zgłoszeń. Dalszy audyt niejawnych zależności i równoważności wyników oraz AL-06–10 pozostają otwarte. E3 i DG-01 27/27 utrzymane; pełna aplikacja odrębna.
