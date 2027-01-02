# ASY — ponowny odbiór dowodowy i językowy (2 I 2027)

24 rozdziały + wprowadzenie. Ponowny audyt każdego rozdziału
w raportach `2027-01-01-ASY-XX-ponowny-audyt.md`, z aktualnymi
macierzami źródłowymi i zależnościami; zmienione źródła i kopie
robocze identyczne. Wszystkie 284 etykiety zachowane. 186 dowodów,
58 przykładów, 259 jednostek. 393/393 odsyłacze (271 wewnętrznych,
122 zewnętrzne, 40 właścicieli spoza skryptu), 57 ścieżek zależności
z dokładnymi hashami. Regresje 24/24: 511214 dokładnych asercji
oraz 2547 kontroli numerycznych. Sześć testów globalnych i integracji
PASS, manifest oraz synchronizacja 146 preambuł PASS.

Uzupełniono dowód twierdzenia Wienera–Ikehary zamiast wcześniejszego
cytowania, reprezentację funkcji parabolicznego walca, oszacowania
całkowe i reszty, ujednolicono pełne nazwy pojęć. Sprawdzono
także wprowadzenie i plan. Regresja nazwisk maskujących pojęcia
obejmuje wcześniej wykryte konstrukcje w nagłówkach (także krótkich),
tytułach jednostek i prozie; nie zastępuje czytania kontekstu.

Pozostawione jawne wyniki zewnętrzne: globalne rozwinięcia Olvera
z normalizacją (ASY-16; lokalna transformacja i kontrola reszty
udowodnione) oraz globalne przedłużanie zanurzeń ciała transszeregów
(ASY-03/24; Corollary 8.10, źródło pierwotne zweryfikowane).
Konsekwencje obu użytych twierdzeń dowiedzione; nie traktujemy
przywołania literatury jako samodzielnego dowodu tego twierdzenia.

Lokalna diagnostyka pełnego składu z fontspec: 159 stron; brak
przepełnień, niezdefiniowanych odsyłaczy i brakujących znaków.
Kanoniczny skład pdfLaTeX, kontrola artefaktu i rejestracja PDF
wymagają dedykowanego CI. Odbiór lokalny nie oznacza jeszcze
potwierdzenia produkcyjnego.
