# RRC — ponowna walidacja zależności i spójności całego tomu

Baza: `63e3d2d56cdac5ce4cd988221c79cc7fbf498847`; 33/33 rzeczywiste bloby zgodne z odbiorami zakresowymi (RRC-33 oczekuje na CI). 32 rozdziały i dodatek A. Manifest: 33/33 rozmiarów i SHA-256, kolejność i kompletność wejść. Zliczenie źródeł: 614 formalnych jednostek twierdzeń, 616 środowisk dowodu (w tym dodatkowe dowody RRC-01 i RRC-19), 89 przykładów i 28 kontrprzykładów oraz 29 listingów w dodatku A. Brak podwójnych etykiet i nierozwiązanych lokalnych odsyłaczy LaTeX: 1245 etykiet, 2201 wystąpień odsyłaczy. Odsyłacze kwalifikowane Atlasu odrębnie kontroluje kanoniczny indeks.

Rewalidacja 15 zmienionych zależności, tylko zakresy faktycznie zmienione (bez ponawiania pełnych audytów rozdziałów). Zachowano wszystkie historyczne etykiety, ponownie sprawdzono 20 odwołań do ich bezpośrednich celów. Trzy zmiany kontekstu nagłówka wynikają z dodania makra atlasref; nagłówki i etykiety pozostają te same. W RRC-33 zmieniono jedynie termin „periodyczna” na „okresowa” w nagłówku używanym przez RRC-30; treść w tym miejscu i cel nie zmieniają znaczenia. Pozostałe wskazane twierdzenia, definicje, równania i przykłady mają zachowane treści. Brak podstaw do powtórnego pełnego audytu matematycznego niezmienionych wejść.

| Rozdział | Zależność | Poprzedni blob | Aktualny blob | Zweryfikowane odwołania |
|---|---|---|---|---|
| 02 | 24 | `b3b0fe3c2efd22079d788eafa891ab103ec50f62` | `7de867b7665c85706138fff1fb2dbff380c2939d` | Brak bezpośredniego odwołania; etykiety zachowane. |
| 09 | 10 | `7c5a6eddab393a55f8266559908736708c6d63b5` | `94e2a05753f97a2f6d78ffa770c3fb9256e25b73` | `chap:pde-embeddings`, `thm:pde10-trace-zero` |
| 11 | 13 | `9ae8fbff0607c075cca22af178258be8c4b983a6` | `3379310f834ced615967055a8a78405604817113` | `thm:pde13-nonhom` |
| 11 | 26 | `ef18aebeb4107cecce40abc46bd4ab2f6119c1ef` | `23a5a4ce99925aef9a21bcdf71bd7aa1b1c4d018` | Brak bezpośredniego odwołania; etykiety zachowane. |
| 12 | 15 | `b4952ce41cfeb61edb446c84bd59948940bed4f6` | `a6c756e96986936c2b1ad8071a3bba96c4f778ac` | `ex:pde15-corner`, `thm:pde15-bootstrap`, `thm:pde15-boundary`, `thm:pde15-h2` |
| 14 | 17 | `996fc169c25e3f3fff8ca9299e229e374a2530db` | `9e37185ab9dad66aa6dcd504248e9859d48dad1f` | `thm:pde17-harnack` |
| 16 | 17 | `996fc169c25e3f3fff8ca9299e229e374a2530db` | `9e37185ab9dad66aa6dcd504248e9859d48dad1f` | `chap:pde17` |
| 18 | 20 | `5f037123b27a7c3e2603b5d44d2ecb86807addd8` | `6b2510d1a16e9993181257ceac9478ae74bad407` | `chap:pde20` |
| 20 | 25 | `ada8028f8fb426d4153a0081807404c0989e9cb0` | `c77d56d0c3321e6454439cc62b9955e666287b0b` | Brak bezpośredniego odwołania; etykiety zachowane. |
| 20 | 27 | `9920d23aa73ed3ef7b21123b205d7d2e4a2ae6b2` | `7bad9dbbddc6fe174b9dcb2e4b85c39ce39e6c43` | Brak bezpośredniego odwołania; etykiety zachowane. |
| 23 | 24 | `b3b0fe3c2efd22079d788eafa891ab103ec50f62` | `7de867b7665c85706138fff1fb2dbff380c2939d` | `chap:pde24`, `def:pde24-kru`, `eq:pde24-kruzineq` |
| 25 | 27 | `9920d23aa73ed3ef7b21123b205d7d2e4a2ae6b2` | `7bad9dbbddc6fe174b9dcb2e4b85c39ce39e6c43` | `chap:pde27`, `eq:pde-v44-torus-scale` |
| 26 | 29 | `25a3f55751f865a4b697887b501c603db99aacdb` | `6fa2d7d4fb5c1f42d33ddf796ec927fb4559fe8b` | `chap:pde29`, `prop:pde-v44-obstacle-projection` |
| 30 | 33 | `b5e9c163549b10f22524bc0175f22f193790d8ca` | `6119e6615891a9a42f6cd42357a6066717d1991a` | `sec:pde30-code` |
| 31 | 32 | `ab1eb44629f66afd9b04b7096a81e7f4d21ec4ed` | `5b6a771a58a37d90824c19d2865b6db9ac2d3683` | `chap:pde32`, `prop:pde-v44-heat-inverse` |

Uaktualniono wprowadzenie do tomu i dodano bezpośrednią kontrolę rozmiarów oraz SHA-256 manifestu w pełnym CI. Odbiór produkcyjny całego tomu pozostaje otwarty.
