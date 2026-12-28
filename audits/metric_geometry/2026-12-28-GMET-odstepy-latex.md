# GMET — korekta brakujących ukośników LaTeX, 28 XII 2026

Zgłoszenie autora: GMET 35.23, brak ukośnika przed qquad w formule lokalnego rozwłóknienia Perelmana. Przeszukano wszystkie 36 rozdziałów. Naprawiono 8 zlepionych poleceń odstępu (7 qquad, 1 quad), w 7 rozdziałach, w tym 2 w GMET-35. Ponadto wykryty w GMET-27 zapis $lambda=0$ poprawiono na symbol $\lambda=0$ zgodny z pozostałą częścią dowodu. Łącznie 9 zmian w 8 rozdziałach; bez zmian etykiet, odsyłaczy i treści merytorycznej.

| Plik | Odstępy | lambda | Blob przed | Blob po |
|---|---:|---:|---|---|
| `chapters/pl/metric_geometry/02-konstrukcje-metryczne.tex` | 1 | 0 | `a2d2092b015e2f7dcdb223b7ced88311946cd88e` | `5e9fd00792eeec09d54f65b70008e6ae8fcee501` |
| `chapters/pl/metric_geometry/10-geometria-cat0-wypuklosc-i-rzuty.tex` | 1 | 0 | `2d1c5af2f722deab36621a7f09265d4da1325e9d` | `489bcf083d59fd08bb91d3e448d55802b64e97c0` |
| `chapters/pl/metric_geometry/19-zwartosc-gromowa-i-zbieznosc-wskazana.tex` | 1 | 0 | `3dca71b8c14ec33d1261ac4f537b122716f8c42c` | `29ac3f2998c11ef7c1ae504b0ae2251378b8ed0e` |
| `chapters/pl/metric_geometry/26-regularnosc-osobliwosci-i-miara-aleksandrowa.tex` | 1 | 0 | `15c8cfec64344882139b56308a473f58c4352620` | `bab00902570b09f4d333af25e94295360af330f7` |
| `chapters/pl/metric_geometry/27-funkcje-polwklesle-i-krzywe-gradientowe.tex` | 0 | 1 | `d9ec8b2ae476145599336c0bbd6b89d6a51b1b54` | `5bf375463e037d7d59da5d1ee5faae10d8cf2f2d` |
| `chapters/pl/metric_geometry/31-geometria-objetosciowa-kierunkow.tex` | 1 | 0 | `4c00c18e98548f1a9d1d8e3114a8fbcb807d6069` | `0c0ae3919f324e470aee141bb2b1886bc0a5b6be` |
| `chapters/pl/metric_geometry/32-istnienie-i-przedluzanie-kwazigeodezyjnych.tex` | 1 | 0 | `2b95c36c79506ec852a8b08a4fe62f58800becd9` | `f82a3333b504a8405f6f049f636253f990c04a7d` |
| `chapters/pl/metric_geometry/35-odwzorowania-dopuszczalne-i-lokalne-rozwloknienia.tex` | 2 | 0 | `deb98d6f960625f5dbeb2b2d3235563a44d35a0d` | `7be01bcf34259ce064aa06c2c0b61b12b456cac5` |

Kontrola: manifest odtworzony po utworzeniu commitu źródłowego d4be0557f3da49bdc277767b1e37673458785db4 (generator czyta HEAD), --check PASS; zmieniło się dokładnie osiem hashy/rozmiarów plików. 195/195 regresji rozdziałowych i 35/35 integracyjnych PASS. Brak gołych quad, qquad w 36 rozdziałach; etykiety, odsyłacze i skład matematyczny z wyjątkiem wskazanej notacji i odstępów identyczne. Produkcyjny CI/PDF oczekuje.
