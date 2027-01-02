# AA-01 — centralny odczyt R3/S3 (08.12.2026)

Zakres zlecony: rozpocząć kontrolę kompletności AA, bez powtarzania odbiorów dowodów. Aktywny katalog zawiera 26 rozdziałów. Odczyt źródła AA-01 przypięty do a712a9726bd6407ab2abf7dd3eb599d02a23d698; ścieżka chapters/pl/abstract_algebra/01-grupy-podgrupy-i-grupy-cykliczne.tex, blob 8e88435871d142f1c49fdb1c663c13fb8cba3c76. Wiersze poniżej odnoszą się do tego bloba.

Centralny odczyt zgłasza usterki właścicielowi (AGENTS.md §2); nie zmienia źródeł, przydziałów ani formalnych rejestrów. Rejestry M/E zawierają historyczne verified/E3 na tym blobie. Nie jest to dowód pokrycia R3/S3.

## Usterki potwierdzone

| ID | Wiersze | R3 | S3 | Uzasadnienie i proponowana korekta |
|---|---|---|---|---|
| AA01-S01 | 16–17 | — | defekt | Wprowadzenie składania funkcji bez ustalenia typów f,g i argumentu x. Podać g:X→Y, f:Y→Z, x∈X, f∘g:X→Z. |
| AA01-S02 | 28–48 | — | defekt | Przykład formalnie stwierdza, że monoid nie jest grupą, oraz używa grupy trywialnej przed definicją grupy (51–66). Przenieść przykład po definicji grupy albo wcześniej opisać wyłącznie warunek odwracalności, bez odwołania do niezdefiniowanej struktury. Zachować etykietę. |
| AA01-S03 | 76–79 | — | defekt | W punkcie (4) parametry a,b nie mają samodzielnie ustalonego zakresu; kwantyfikator z punktu (3) jest lokalny. Podać „dla dowolnych a,b∈G” oraz że rozwiązania szukamy w G. |
| AA01-S04 | 180–187, 286, 314–318 | — | defekt | Zdefiniowano cykl, lecz nie nazwano cyklu długości dwa transpozycją przed użyciem tej nazwy. Dopisać tę identyfikację przy definicji cyklu i wskazać 1≤i<n przy rodzinie transpozycji sąsiednich. |
| AA01-S05 | 407–416, 443–456 | — | defekt | Przy pierwszym użyciu obrotu i odbicia nie ustalono przestrzeni, grupy odwzorowań ani jej działania. Podać kwadrat Q⊂R², izometrie R²→R² zachowujące Q, składanie, obrót wokół środka i tożsamość e; ustalić wybór v₀ i indeksowanie, a we wzorze postaci normalnych i,j∈Z. Iloczyn skalarny w uzasadnieniu wskazać jako euklidesowy w R². |
| AA01-S06 | 552–559, 573–574 | — | defekt | Rząd elementu zdefiniowano jako liczbę elementów podgrupy, a następnie użyto ∞ bez ustalenia, czy chodzi o moc czy symbol nieskończonego rzędu. Przyjąć jawnie rząd w N_{>0}∪{∞}, równy liczności w przypadku skończonym, z ∞ w przeciwnym razie (lub konsekwentnie moc i osobną konwencję). |
| AA01-RS07 | 592–605 | defekt kompletności sformułowania | defekt | W klasyfikacji skończonej grupy cyklicznej podano klasy reszt i izomorfizm, lecz nie ustalono działania grupowego w dziedzinie Z/dZ aż do dowodu (612–618). Przed twierdzeniem wprowadzić zbiór klas, dodawanie [a]+[b]=[a+b] i ustalić, że d≥1; dobrze określoność i aksjomaty nadal wykazać w dowodzie lub użyć wcześniejszego jawnego wyniku. Nie kwestionuje się prawdziwości klasyfikacji dla zwykłej addytywnej grupy ilorazowej. |

## Dodatkowe ustalenie wymagające uzgodnienia, nie potwierdzony błąd

Wiersze 19–26: obecna definicja półgrupy dopuszcza S=∅. Jest to spójna konwencja, jednak trzeba ustalić, czy ma obowiązywać globalnie, i jawnie odróżnić ją od konwencji wymagającej niepustości. Nie narzucać zmiany bez sprawdzenia zależności.

## Pokrycie pierwszego odczytu sformułowań

P = brak wykrytego defektu w tym odczycie, nie formalny PASS; D = defekt; O = otwarte uzgodnienie. Ocena ograniczona do kompletności sformułowań i kontekstów, nie ponowny dowód prawdziwości wszystkich wyników.

| Jednostka (wiersze) | R3 | S3 |
|---|---|---|
| Definicja działania, półgrupy i monoidu 19–26 | O | O |
| Definicja grupy 51–66 | P | P |
| Lemat jednoznaczności 68–81 | P | D |
| Definicja potęg 112–116 | P | P |
| Lemat potęg 118–124 | P | P |
| Definicja grupy permutacji 180–187 | P | D |
| Definicja podgrupy 222–227 | P | P |
| Kryterium podgrupy 229–240 | P | P |
| Definicja znaku i A_n 265–275 | P | P |
| Lemat znaku 277–284 | P | P |
| Lemat przecięć 469–474 | P | P |
| Definicja generowania 483–490 | P | P |
| Opis podgrupy generowanej 492–499 | P | P |
| Definicja rzędu 552–559 | P | D |
| Lemat najmniejszej potęgi 561–575 | P | D (konwencja ∞) |
| Klasyfikacja grup cyklicznych 595–605 | D | D |
| Podgrupy Z 629–634 | P | P |
| Podgrupy grupy cyklicznej 648–655 | P | P |
| Bézout 683–688 | P | P |
| Rząd potęgi 704–710 | P | P |
| Przykład monoidów 28–49 | P | D |
| Grupy liczbowe 157–178 | P | P |
| S3 189–220 | P | P |
| A4 332–365 | P | D (odziedziczona nazwa transpozycji) |
| Grupy macierzowe 367–405 | P | P |
| Symetrie kwadratu 407–466 | P | D |
| Suma/iloczyn podgrup 514–549 | P | P |
| Z/12Z 727–771 | P | D (odziedziczony kontekst klas) |
| Uwagi 103–109, 773–782 | P | P |

Tekst ciągły 1–18, 110–111, 468, 551, 592–594, 682, 784–791 odczytany w kontekście powyższych jednostek; defekt w 16–17. Bloki dowodów 82–101, 125–155, 241–263, 285–330, 475–481, 500–512, 576–590, 606–627, 635–646, 656–680, 689–702, 711–725 przejrzane jako kontekst sformułowań; ich odrębne jednostkowe potwierdzenie R3/S3 pozostaje otwarte (nie powtarzać audytu poprawności dowodów). Nie deklarowano formalnego DK-01.

## Dalszy krok

Przekazać wykaz właścicielowi AA; audyt odczytowy AA-02–04 może być kontynuowany bez edycji źródeł. Właściciel uzgadnia konwencję półgrupy i dokonuje celowanych napraw, następnie odbiera zmienione jednostki zgodnie z AGENTS.md. Nie uruchomiono CI ani nie kontrolowano PDF; nie zmieniono źródeł ani rejestrów. Postęp pierwszego odczytu sformułowań: 1/26 aktywnych rozdziałów; pełny formalny odbiór R3/S3: nieustalony, AA-01 otwarty.
