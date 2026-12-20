# AZ1-45 — przygotowanie, partia 2 (20.12.2026)

Baza: `854656ec0561b7d332e78bc057c697efa9d850fb`; rodzic: `b4d06aaff5e00bad486609c3634e54970b6e4632`. Równoległa delta: RP4-13/15 i HA-20; brak zmian w AZ I, źródłach właścicieli i ich wpisach DG-01/E3. Zachowana w całości.

Szkic: `drafts/pl/complex_analysis_i/45-interpolacja-holomorficzna.tex`. Blob `4041571be27b74f7450abcdb16bd63904724d08c` → `bf31cab9aecf763b05dee4d2865be21c09615ffe`. Wprowadzenie i §1–2 zachowane bez zmian (poza komentarzem nagłówkowym).

## §3 — skalarna interpolacja Nevanlinny–Picka

- Definicja macierzy Picka i kryterium dodatniej półokreśloności.
- Lemat: diagonalna kongruencja i dopełnienie Schura przy ścisłym pivocie; równoważność dodatniości, spadek rzędu dokładnie o jeden.
- Dowód indukcyjny twierdzenia Picka, uwzględniający wartości poza domkniętym dyskiem i pivot brzegowy. Redukcja Schura z §2, bez kopiowania dowodu operatorowego OP-21.
- Lemat: odwrotna redukcja zwiększa stopień skończonego iloczynu Blaschkego dokładnie o jeden, z zastosowaniem twierdzenia Rouchégo.
- Parametryzacja całego zbioru interpolantów w przypadku dodatnio określonym; przypadek osobliwy: jednoznaczność i stopień iloczynu Blaschkego równy rzędowi macierzy Picka (również rząd zero).
- Minimum normy w H∞: dodatnia określoność macierzy Grama, iloraz Rayleigha, próg dodatniej półokreśloności, jednoznaczny interpolant normowo optymalny dla niezerowych danych, dane zerowe osobno; ekstremalność dla ograniczenia normy 1.

## Kontrola przygotowawcza (nie jest odbiorem audytowym)

- §3: 6 jednostek formalnych i 5 dowodów; łącznie §1–3: 12 jednostek, 9 dowodów, 880 wierszy.
- Parser: 16 etykiet bez duplikatów, 22/22 kwalifikowane odsyłacze (19 różnych celów), 19/19 lokalne; resolver lokalny na 51 dokumentach właścicielskich/porównawczych PASS.
- Zgodność zagnieżdżenia środowisk, skaner kontekstowy: 0 kandydatów; self-test PASS. Zakazana terminologia nietangencjalna: 0 trafień.
- Właściciele rzeczywistych odsyłaczy (11/11 zachowanych; statusy odczytane z rejestrów, nie nadawane w tej partii):

| Ścieżka | Blob | DG-01 | E |
|---|---|---|---|
| `chapters/pl/complex_analysis_i/09-analitycznosc.tex` | `a4d65eb2a4b36b2d7c34be313b291b8da818c559` | verified | E3 |
| `chapters/pl/complex_analysis_i/10-podstawowe-twierdzenia.tex` | `fc45bb597160c6dbfff3f1b79ed2557c43bc3c7c` | verified | E3 |
| `chapters/pl/complex_analysis_i/26-lemat-schwarza-i-geometria-dysku.tex` | `39f3eac7553a2c262bbd8e58e89503203e320c42` | verified | E3 |
| `chapters/pl/complex_analysis_i/36-iloczyny-holomorficzne.tex` | `1e646c4b27adfb1de2d23f45969f8b704c361a0d` | verified | E3 |
| `chapters/pl/complex_analysis_i/37-twierdzenie-mittag-lefflera.tex` | `e8d4fdfb483b4feb7833b5ef88b1ee69b1172503` | verified | E3 |
| `chapters/pl/complex_analysis_i/42-przestrzenie-hardyego.tex` | `4211c95875af495a0bc03592668b238388a3c468` | verified | E3 |
| `chapters/pl/complex_analysis_i/43-faktoryzacja-hardyego.tex` | `53b676f0db93df56b9e1a286131d7201f0709a43` | verified | E3 |
| `chapters/pl/operator_theory/21-rachunek-h-infinity-i-interpolacja-nevanlinny-picka.tex` | `914b21362f0cc1b3822691baf806bf04dae1104e` | in_progress | E3 |
| `chapters/pl/operator_theory/25-przestrzenie-hilberta-z-jadrem-reprodukujacym.tex` | `26aac2c4549fe31d13f05c34edeacf6ce1b0498b` | in_progress | E3 |
| `chapters/pl/linear_algebra/16-macierze-dodatnie-i-rachunek-blokowy.tex` | `fe3437900b1899f83fad97659bd94cd43aece2bc` | verified | E3 |
| `chapters/pl/complex_analysis_i/17-zasada-argumentu.tex` | `aa153a8726c57a1bdf4af6525a0ca5960f13293b` | verified | E3 |

## Następnie

§4: wielokrotne węzły, dane pochodnych, interpolacja Carathéodory’ego–Fejéra; §5: macierzowa wersja twierdzenia Picka i właściwe odsyłacze do OP. Następnie jeden audyt naprawczy, jeden E3/DG-01 oraz jeden R3/S3 według skróconej procedury. Przed aktywacją nie uruchamiano CI/PDF i nie formalizowano rejestrów; 48/50 rozdziałów aktywnych.
